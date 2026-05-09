<template>
  <div id="app">
    <h1>Warehouse Security Dashboard</h1>
    <CameraView :cameraId="1" />
    <AccessControl :accessPointId="1" />
  </div>
</template>

<script setup>
import CameraView from './components/CameraView.vue'
import AccessControl from './components/AccessControl.vue'
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
</style>
