#Requires -Version 5.1
<#
.SYNOPSIS
  Creates the private GitHub repository for DARIOS AI and configures branches, protection rules, and repo settings.

.DESCRIPTION
  Prerequisites:
    - GitHub CLI: https://cli.github.com/
    - Authenticated: gh auth login
    - Git initialized in this directory with at least one commit

  Usage:
    .\scripts\setup-github-repo.ps1
    .\scripts\setup-github-repo.ps1 -RepoName "darios-ai" -Owner "your-username"
#>
param(
    [string]$RepoName = "darios-ai",
    [string]$Owner = "",
    [switch]$SkipPush
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

function Write-Step($msg) { Write-Host "`n==> $msg" -ForegroundColor Cyan }

function Invoke-GhJsonApi {
    param(
        [string]$Endpoint,
        [string]$Method = "GET",
        [hashtable]$Body = $null
    )
    if ($Body) {
        $json = $Body | ConvertTo-Json -Depth 20 -Compress
        $json | gh api $Endpoint -X $Method --input -
    } else {
        gh api $Endpoint -X $Method
    }
}

# --- Auth check ---
Write-Step "Checking GitHub CLI authentication"
$authOk = $true
try {
    gh auth status 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { $authOk = $false }
} catch {
    $authOk = $false
}

if (-not $authOk) {
    Write-Host "Not logged in. Run: gh auth login" -ForegroundColor Red
    exit 1
}

if (-not $Owner) {
    $Owner = gh api user --jq .login
    Write-Host "Using GitHub owner: $Owner"
}

$FullRepo = "$Owner/$RepoName"

# --- Git check ---
Write-Step "Verifying local git repository"
if (-not (Test-Path ".git")) {
    Write-Host "Run 'git init' and commit first." -ForegroundColor Red
    exit 1
}

$branch = git branch --show-current
if ($branch -ne "main") {
    Write-Host "Warning: current branch is '$branch', expected 'main'" -ForegroundColor Yellow
}

# --- Create remote repo ---
Write-Step "Creating private repository: $FullRepo"
$remoteExists = $false
try {
    git remote get-url origin 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) { $remoteExists = $true }
} catch { }

if ($remoteExists) {
    Write-Host "Remote 'origin' already exists."
} else {
    gh repo create $RepoName `
        --private `
        --description "DARIOS AI - The Wanderer Above the Sea of Data. Privacy-first local AI desktop assistant." `
        --source=. `
        --remote=origin `
        --disable-wiki
    if ($LASTEXITCODE -ne 0) { exit 1 }
}

# --- Push branches ---
if (-not $SkipPush) {
    Write-Step "Pushing branches (main, develop)"
    git push -u origin main
    git push -u origin develop
}

# --- Repository settings ---
Write-Step "Configuring repository settings"
gh repo edit $FullRepo `
    --enable-issues `
    --enable-projects `
    --enable-discussions `
    --delete-branch-on-merge `
    --add-topic "ai-assistant" `
    --add-topic "local-llm" `
    --add-topic "ollama" `
    --add-topic "tauri" `
    --add-topic "fastapi" `
    --add-topic "docker" `
    --add-topic "devsecops" `
    --add-topic "privacy" `
    --add-topic "voice-assistant" `
    --add-topic "darios-ai"

# --- Replace placeholder username in .github/ templates ---
$placeholderFiles = Get-ChildItem -Path ".github" -Recurse -File -Include "*.yml", "*.yaml", "CODEOWNERS"
$needsCommit = $false
foreach ($file in $placeholderFiles) {
    $content = Get-Content $file.FullName -Raw
    if ($content -match 'YOUR_GITHUB_USERNAME|YOUR_USERNAME') {
        $updated = $content -replace 'YOUR_GITHUB_USERNAME', $Owner -replace 'YOUR_USERNAME', $Owner
        Set-Content $file.FullName -Value $updated -NoNewline
        git add $file.FullName
        $needsCommit = $true
    }
}
if ($needsCommit) {
    git commit -m "chore: set GitHub owner placeholders to @$Owner"
    if (-not $SkipPush) { git push origin main }
}

# --- Branch protection: main ---
Write-Step "Setting branch protection on 'main'"
$mainProtection = @{
    required_status_checks = @{
        strict = $true
        contexts = @("Backend (Python)", "Desktop (Node)", "Docker Compose validation")
    }
    enforce_admins = $true
    required_pull_request_reviews = @{
        dismiss_stale_reviews = $true
        require_code_owner_reviews = $true
        required_approving_review_count = 1
    }
    restrictions = $null
    required_linear_history = $true
    allow_force_pushes = $false
    allow_deletions = $false
    block_creations = $false
    required_conversation_resolution = $true
}

try {
    Invoke-GhJsonApi -Endpoint "repos/$FullRepo/branches/main/protection" -Method PUT -Body $mainProtection
} catch {
    Write-Host "Full main protection failed - trying simplified rules..." -ForegroundColor Yellow
    $simpleMain = @{
        required_pull_request_reviews = @{
            required_approving_review_count = 1
        }
        enforce_admins = $false
        restrictions = $null
        allow_force_pushes = $false
        allow_deletions = $false
    }
    Invoke-GhJsonApi -Endpoint "repos/$FullRepo/branches/main/protection" -Method PUT -Body $simpleMain
}

# --- Branch protection: develop ---
Write-Step "Setting branch protection on 'develop'"
$developProtection = @{
    required_status_checks = @{
        strict = $true
        contexts = @("Backend (Python)", "Desktop (Node)", "Docker Compose validation")
    }
    enforce_admins = $false
    required_pull_request_reviews = @{
        dismiss_stale_reviews = $true
        required_approving_review_count = 0
    }
    restrictions = $null
    allow_force_pushes = $false
    allow_deletions = $false
    required_conversation_resolution = $true
}

try {
    Invoke-GhJsonApi -Endpoint "repos/$FullRepo/branches/develop/protection" -Method PUT -Body $developProtection
} catch {
    Write-Host "Full develop protection failed - trying simplified rules..." -ForegroundColor Yellow
    $simpleDevelop = @{
        required_pull_request_reviews = @{ required_approving_review_count = 0 }
        enforce_admins = $false
        restrictions = $null
        allow_force_pushes = $false
        allow_deletions = $false
    }
    Invoke-GhJsonApi -Endpoint "repos/$FullRepo/branches/develop/protection" -Method PUT -Body $simpleDevelop
}

# --- Repository ruleset ---
Write-Step "Creating repository ruleset"
$ruleset = @{
    name = "Protect main and develop"
    target = "branch"
    enforcement = "active"
    conditions = @{
        ref_name = @{
            include = @("~DEFAULT_BRANCH", "refs/heads/develop")
            exclude = @()
        }
    }
    rules = @(
        @{ type = "deletion" }
        @{ type = "non_fast_forward" }
        @{
            type = "pull_request"
            parameters = @{
                required_approving_review_count = 1
                dismiss_stale_reviews_on_push = $true
                require_code_owner_review = $true
                require_last_push_approval = $false
            }
        }
    )
    bypass_actors = @()
}

try {
    Invoke-GhJsonApi -Endpoint "repos/$FullRepo/rulesets" -Method POST -Body $ruleset
} catch {
    Write-Host "Ruleset creation skipped (permissions or plan limits)." -ForegroundColor Yellow
}

# --- Default branch & security ---
Write-Step "Setting default branch and security features"
gh repo edit $FullRepo --default-branch main
try { Invoke-GhJsonApi -Endpoint "repos/$FullRepo/vulnerability-alerts" -Method PUT } catch { }
try { Invoke-GhJsonApi -Endpoint "repos/$FullRepo/automated-security-fixes" -Method PUT } catch { }

Write-Step "Done!"
Write-Host "Repository: https://github.com/$FullRepo" -ForegroundColor Green
Write-Host "Branches:   main (production), develop (integration)" -ForegroundColor Green
Write-Host "Next:       git checkout develop" -ForegroundColor Green
