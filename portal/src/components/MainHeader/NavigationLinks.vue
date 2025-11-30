<script setup lang="ts">
import { markRaw } from 'vue'

import { RouterLink } from 'vue-router'

import {
  NavigationMenu,
  NavigationMenuItem,
  NavigationMenuLink,
  NavigationMenuList,
} from '@/components/ui/navigation-menu'

const links = [
  { to: 'home', value: 'Inicio' },
  { to: 'sites.index', value: 'Sitios' },
]
</script>

<template>
  <NavigationMenu class="me-auto">
    <NavigationMenuList>
      <NavigationMenuItem v-for="link in links" :key="link.to">
        <NavigationMenuLink :as="markRaw(RouterLink)" :to="{ name: link.to }">
          {{ link.value }}
        </NavigationMenuLink>
      </NavigationMenuItem>
    </NavigationMenuList>
  </NavigationMenu>
</template>
