// File: overlay-engine/renderer.js

import { SceneManager } from './scenes/SceneManager.js';

const canvas = document.getElementById('overlay');
const ctx = canvas.getContext('2d');
const sceneManager = new SceneManager();

function loop(timestamp) {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    sceneManager.render(ctx, timestamp);
    requestAnimationFrame(loop);
}

document.addEventListener('DOMContentLoaded', () => {
    canvas.width = 1920;
    canvas.height = 1080;
    loop();
});
