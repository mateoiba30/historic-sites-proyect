<script setup lang="ts">
import ColorMode from './ColorMode.vue'
import Text from '../Text.vue'
import { RouterLink } from 'vue-router'

import NavigationLinks from './NavigationLinks.vue'
import { Button } from '../ui/button'
import NavUser from './NavUser.vue'
import { useGoogleAuthWithRedirect } from '@/composables/useGoogleAuthWithRedirect'
import { useAuthStore } from '@/stores'


const authStore = useAuthStore()

const { loginWithRedirectToCurrentPath } = useGoogleAuthWithRedirect()
</script>

<template>
  <header class="border-b flex items-center p-4 gap-4">
    <Text :as="RouterLink" :to="{ name: 'home' }" variant="h4">histori.ar</Text>
    <NavigationLinks />

    <template v-if="!authStore.isAuthenticated">
      <ColorMode />
      <Button variant="secondary" @click="loginWithRedirectToCurrentPath">Iniciar sesión</Button>
    </template>
    <NavUser v-else />
  </header>
</template>
