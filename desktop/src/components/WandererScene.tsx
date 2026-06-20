import { useEffect, useRef } from "react";
import type { AssistantState } from "../types";

interface Props {
  state: AssistantState;
}

export function WandererScene({ state }: Props) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let frame = 0;
    let animId = 0;

    const resize = () => {
      canvas.width = canvas.offsetWidth * devicePixelRatio;
      canvas.height = canvas.offsetHeight * devicePixelRatio;
      ctx.scale(devicePixelRatio, devicePixelRatio);
    };
    resize();
    window.addEventListener("resize", resize);

    const particles: Array<{
      x: number;
      y: number;
      vx: number;
      vy: number;
      size: number;
      type: string;
      alpha: number;
    }> = [];

    const types = ["code", "ticket", "doc", "docker", "shield", "wave"];
    for (let i = 0; i < 40; i++) {
      particles.push({
        x: Math.random() * canvas.offsetWidth,
        y: canvas.offsetHeight * 0.4 + Math.random() * canvas.offsetHeight * 0.5,
        vx: (Math.random() - 0.5) * 0.3,
        vy: (Math.random() - 0.5) * 0.2,
        size: 2 + Math.random() * 4,
        type: types[i % types.length],
        alpha: 0.2 + Math.random() * 0.5,
      });
    }

    const draw = () => {
      const w = canvas.offsetWidth;
      const h = canvas.offsetHeight;
      frame++;

      const isWarning = state === "warning";
      const isDone = state === "completed";
      const isSearching = state === "searching";

      // Sky gradient
      const sky = ctx.createLinearGradient(0, 0, 0, h);
      if (isWarning) {
        sky.addColorStop(0, "#0a0612");
        sky.addColorStop(1, "#1a0a10");
      } else if (isDone) {
        sky.addColorStop(0, "#1a2840");
        sky.addColorStop(0.6, "#3d5a80");
        sky.addColorStop(1, "#ffd89b");
      } else {
        sky.addColorStop(0, "#060d18");
        sky.addColorStop(0.5, "#0c1829");
        sky.addColorStop(1, "#142238");
      }
      ctx.fillStyle = sky;
      ctx.fillRect(0, 0, w, h);

      // Mist layers
      const mistY = h * 0.45;
      for (let layer = 0; layer < 5; layer++) {
        const offset = Math.sin(frame * 0.008 + layer) * 20;
        const grad = ctx.createLinearGradient(0, mistY + layer * 30, 0, h);
        grad.addColorStop(0, `rgba(100, 180, 220, ${0.03 + layer * 0.02})`);
        grad.addColorStop(1, `rgba(60, 120, 180, ${0.08 + layer * 0.03})`);
        ctx.fillStyle = grad;
        ctx.beginPath();
        ctx.moveTo(0, mistY + layer * 25 + offset);
        ctx.bezierCurveTo(w * 0.3, mistY + 40 + offset, w * 0.7, mistY + 10 - offset, w, mistY + 30);
        ctx.lineTo(w, h);
        ctx.lineTo(0, h);
        ctx.closePath();
        ctx.fill();
      }

      // Horizon sunrise when done
      if (isDone) {
        const sunGrad = ctx.createRadialGradient(w * 0.5, h * 0.55, 0, w * 0.5, h * 0.55, w * 0.4);
        sunGrad.addColorStop(0, "rgba(255, 200, 120, 0.4)");
        sunGrad.addColorStop(1, "rgba(255, 200, 120, 0)");
        ctx.fillStyle = sunGrad;
        ctx.fillRect(0, h * 0.35, w, h * 0.65);
      }

      // Floating data particles
      particles.forEach((p) => {
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0) p.x = w;
        if (p.x > w) p.x = 0;
        if (p.y < mistY) p.y = h;
        if (p.y > h) p.y = mistY;

        const glow = isSearching ? 0.8 : p.alpha;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fillStyle = isWarning
          ? `rgba(255, 80, 80, ${glow})`
          : `rgba(80, 200, 255, ${glow * 0.6})`;
        ctx.fill();
      });

      // Scanning beam
      if (isSearching) {
        const scanX = (frame * 3) % w;
        const beam = ctx.createLinearGradient(scanX - 40, 0, scanX + 40, 0);
        beam.addColorStop(0, "rgba(0,200,255,0)");
        beam.addColorStop(0.5, "rgba(0,200,255,0.25)");
        beam.addColorStop(1, "rgba(0,200,255,0)");
        ctx.fillStyle = beam;
        ctx.fillRect(0, mistY, w, h - mistY);
      }

      // Red lighthouse beam
      if (isWarning) {
        const angle = Math.sin(frame * 0.02) * 0.5;
        ctx.save();
        ctx.translate(w * 0.5, h * 0.3);
        ctx.rotate(angle);
        const beam = ctx.createLinearGradient(0, 0, w, 0);
        beam.addColorStop(0, "rgba(255, 50, 50, 0.5)");
        beam.addColorStop(1, "rgba(255, 50, 50, 0)");
        ctx.fillStyle = beam;
        ctx.fillRect(0, -20, w, 40);
        ctx.restore();
      }

      // Wanderer silhouette
      const cx = w * 0.5;
      const baseY = mistY - 10;
      ctx.fillStyle = isDone ? "rgba(200, 220, 255, 0.9)" : "rgba(20, 30, 50, 0.95)";
      ctx.beginPath();
      // Head
      ctx.arc(cx, baseY - 55, 8, 0, Math.PI * 2);
      // Body
      ctx.moveTo(cx, baseY - 47);
      ctx.lineTo(cx, baseY - 15);
      // Legs
      ctx.lineTo(cx - 12, baseY + 5);
      ctx.moveTo(cx, baseY - 15);
      ctx.lineTo(cx + 12, baseY + 5);
      // Cloak
      ctx.moveTo(cx, baseY - 45);
      ctx.quadraticCurveTo(cx - 25, baseY - 20, cx - 18, baseY + 8);
      ctx.moveTo(cx, baseY - 45);
      ctx.quadraticCurveTo(cx + 25, baseY - 20, cx + 18, baseY + 8);
      ctx.strokeStyle = isDone ? "rgba(200, 220, 255, 0.7)" : "rgba(40, 60, 90, 0.8)";
      ctx.lineWidth = 3;
      ctx.stroke();
      ctx.fill();

      animId = requestAnimationFrame(draw);
    };

    draw();
    return () => {
      cancelAnimationFrame(animId);
      window.removeEventListener("resize", resize);
    };
  }, [state]);

  return <canvas ref={canvasRef} className="wanderer-canvas" aria-hidden="true" />;
}
