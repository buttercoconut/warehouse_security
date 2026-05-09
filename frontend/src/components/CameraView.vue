<template>
  <div class="camera-view">
    <h2>Camera {{ cameraId }}</h2>
    <video ref="video" autoplay playsinline muted></video>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { io } from 'socket.io-client'

const props = defineProps({
  cameraId: { type: Number, required: true }
})

const video = ref(null)
let socket = null

const connectStream = () => {
  // Connect to backend WebSocket that streams MJPEG or WebRTC
  socket = io(`http://localhost:8000`, { transports: ['websocket'] })
  socket.emit('join_camera', { cameraId: props.cameraId })

  socket.on('camera_frame', (data) => {
    // data is base64 image string
    if (video.value) {
      video.value.src = `data:image/jpeg;base64,${data}`
    }
  })
}

onMounted(() => {
  connectStream()
})

onBeforeUnmount(() => {
  if (socket) socket.disconnect()
})
</script>

<style scoped>
.camera-view {
  width: 640px;
  margin: 0 auto;
}
video {
  width: 100%;
  height: auto;
  background: #000;
}
</style>
