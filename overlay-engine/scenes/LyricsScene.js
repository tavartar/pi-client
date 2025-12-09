// File: overlay-engine/scenes/LyricsScene.js

export class LyricsScene {
    render(ctx, timestamp) {
        ctx.fillStyle = "#FFF";
        ctx.font = "48px sans-serif";
        ctx.fillText("♫ Sample lyrics line here ♫", 100, 500);
    }
}
