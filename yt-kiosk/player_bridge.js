// File: yt-kiosk/player_bridge.js

let player;

window.onYouTubeIframeAPIReady = function () {
  player = new YT.Player('player', {
    height: '100%',
    width: '100%',
    playerVars: { autoplay: 1, controls: 0, modestbranding: 1, rel: 0 },
    events: {
      onReady: onPlayerReady,
    }
  });
};

function onPlayerReady(event) {
  console.log("[YT] Player ready");
}

function handleCommand(cmd) {
  if (!player) return;

  switch (cmd.type) {
    case "load_video":
      player.loadVideoById(cmd.video_id);
      break;
    case "play":
      player.playVideo();
      break;
    case "pause":
      player.pauseVideo();
      break;
    case "seek":
      player.seekTo(cmd.timestamp || 0, true);
      break;
    case "mute":
      player.mute();
      break;
    case "unmute":
      player.unMute();
      break;
    default:
      console.warn("[YT] Unknown command:", cmd);
  }
}

// Example: Listen to messages from WebSocket relay (to be integrated)
window.addEventListener("message", (event) => {
  try {
    const cmd = JSON.parse(event.data);
    handleCommand(cmd);
  } catch (err) {
    console.error("[YT] Invalid command format:", err);
  }
});
