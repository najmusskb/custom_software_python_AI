<script setup>
import { RouterLink } from "vue-router";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();
</script>

<template>
  <header class="navbar">
    <div class="navbar-inner container">
      <RouterLink to="/" class="brand">{{ appStore.appName }}</RouterLink>
      <nav class="nav-links">
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/about">About</RouterLink>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.navbar {
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
}

.navbar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 1rem;
  padding-bottom: 1rem;
}

.brand {
  font-size: 1.25rem;
  font-weight: 700;
}

.nav-links {
  display: flex;
  gap: 1.25rem;
}

.nav-links a.router-link-active {
  font-weight: 600;
  color: #2563eb;
}
</style>
