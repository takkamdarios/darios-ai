# Branch protection and repository rules are applied via scripts/setup-github-repo.ps1
# after the private repository is created on GitHub.
#
# Protected branches:
#   - main    — production; requires PR, 1 review, CI passing, no force push
#   - develop — integration; requires PR, CI passing, no force push
#
# See scripts/setup-github-repo.ps1 for the full rule configuration.
