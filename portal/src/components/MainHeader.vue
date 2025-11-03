<script setup lang="ts">
import ColorMode from './ColorMode.vue'
import Text from './Text.vue'
import { RouterLink } from 'vue-router'
import {
  NavigationMenu,
  NavigationMenuList,
  NavigationMenuItem,
  NavigationMenuLink,
} from './ui/navigation-menu'

const links = [{ to: 'sites.index', value: 'Sitios' }]
</script>

<template>
  <header class="border-b flex items-center p-4 gap-4">
    <Text :as="RouterLink" :to="{ name: 'home' }" variant="h4">histori.ar</Text>
    <NavigationMenu class="me-auto">
      <NavigationMenuList>
        <NavigationMenuItem v-for="link in links" :key="link.to">
          <NavigationMenuLink :as="RouterLink" :to="{ name: link.to }">
            {{ link.value }}
          </NavigationMenuLink>
        </NavigationMenuItem>
      </NavigationMenuList>
    </NavigationMenu>
    <ColorMode />
  </header>
</template>
