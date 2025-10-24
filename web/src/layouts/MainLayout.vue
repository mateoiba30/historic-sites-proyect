<script setup lang="ts">
import MainHeader from '@/components/MainHeader.vue'
</script>

<template>
  <MainHeader />

  <main class="p-4">
    <slot></slot>
  </main>
</template>
