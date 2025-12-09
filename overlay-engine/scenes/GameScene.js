// File: overlay-engine/scenes/GameScene.js

export class GameScene {
    render(ctx, timestamp) {
        ctx.fillStyle = "#FFD700";
        ctx.font = "64px serif";
        ctx.fillText("🎲 Game result coming...", 100, 400);
    }
}
