<template>
  <div class="access-control">
    <h2>Access Point {{ accessPointId }}</h2>
    <button @click="toggleAccess" :disabled="loading">{{ statusText }}</button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const props = defineProps({
  accessPointId: { type: Number, required: true }
})

const status = ref('closed')
const loading = ref(false)

const statusText = computed(() => {
  return status.value === 'open' ? 'Close Door' : 'Open Door'
})

const toggleAccess = async () => {
  loading.value = true
  try {
    const res = await axios.post(`http://localhost:8000/access/${props.accessPointId}/toggle`)
    status.value = res.data.status
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

// Poll current status on mount
import { onMounted } from 'vue'

onMounted(async () => {
  try {
    const res = await axios.get(`http://localhost:8000/access/${props.accessPointId}`)
    status.value = res.data.status
  } catch (e) {
    console.error(e)
  }
})
</script>

<style scoped>
.access-control {
  margin-top: 20px;
}
button {
  padding: 10px 20px;
  font-size: 1rem;
}
</style>
