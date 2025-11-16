<script setup lang="ts">
import ColorMode from './ColorMode.vue'
import Text from '../Text.vue'
import { RouterLink } from 'vue-router'

import NavigationLinks from './NavigationLinks.vue'
import { LOGIN_URL, useGetCurrentUserQuery } from '@/api/auth'
import { Button } from '../ui/button'
import NavUser from './NavUser.vue'
const { data } = useGetCurrentUserQuery()

</script>

<template>
  <header class="border-b flex items-center p-4 gap-4">
    <Text :as="RouterLink" :to="{ name: 'home' }" variant="h4">histori.ar</Text>
    <NavigationLinks />

    <template v-if="!data">
      <ColorMode />
      <Button variant="secondary" as="a" :href="LOGIN_URL">
        Iniciar sesión
      </Button>
    </template>
    <NavUser v-else />
  </header>
</template>
