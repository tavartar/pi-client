// File: overlay-engine/scenes/SceneManager.js

import { LyricsScene } from './LyricsScene.js';
import { GameScene } from './GameScene.js';

export class SceneManager {
    constructor() {
        this.current = new LyricsScene(); // Default scene
    }

    render(ctx, timestamp) {
        if (this.current && this.current.render) {
            this.current.render(ctx, timestamp);
        }
    }

    switchTo(sceneType) {
        switch (sceneType) {
            case 'lyrics': this.current = new LyricsScene(); break;
            case 'game': this.current = new GameScene(); break;
            default: console.warn("Unknown scene:", sceneType);
        }
    }
}
