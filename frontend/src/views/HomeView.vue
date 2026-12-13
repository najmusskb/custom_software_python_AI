<script setup>
import { onMounted, ref } from "vue";
import { fetchHealth } from "@/services/api";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();
const status = ref("Checking backend connection...");

onMounted(async () => {
  try {
    const data = await fetchHealth();
    status.value = `Connected: ${data.service} (${data.status})`;
  } catch {
    status.value = "Backend not reachable yet (start Django on port 8000).";
  }
});
</script>

<template>
  <section class="card">
    <h1>{{ appStore.displayName }}</h1>
    <p>Django REST Framework + Vue 3 (Vite) project structure is ready.</p>
    <p class="status">{{ status }}</p>
  </section>
</template>

<style scoped>
.card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 0.5rem;
  padding: 1.5rem;
}

.card h1 {
  margin-bottom: 0.5rem;
}

.status {
  margin-top: 1rem;
  font-size: 0.95rem;
  color: #475569;
}
</style>
