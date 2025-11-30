<script setup lang="ts">
import { computed } from 'vue'

import { useColorMode } from '@vueuse/core'
import { RouterLink } from 'vue-router'

import { ChevronDown, LogOut, Monitor, Moon, Sun, User } from 'lucide-vue-next'

import Avatar from '@/components/ui/avatar/Avatar.vue'
import AvatarFallback from '@/components/ui/avatar/AvatarFallback.vue'
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuPortal,
  DropdownMenuSeparator,
  DropdownMenuSub,
  DropdownMenuSubContent,
  DropdownMenuSubTrigger,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu'

import { useAuthStore } from '@/stores'
import Text from '../Text.vue'

const authStore = useAuthStore()

const mode = useColorMode()

const full_name = computed(
  () =>
    `${authStore.currentUser?.first_name} ${authStore.currentUser?.last_name}`,
)
const initials = computed(
  () =>
    `${authStore.currentUser?.first_name.charAt(0)}${authStore.currentUser?.last_name.charAt(0)}`,
)
</script>

<template>
  <DropdownMenu>
    <DropdownMenuTrigger as-child>
      <div
        class="flex items-center gap-2 hover:bg-primary/7 data-[state=open]:bg-sidebar-accent data-[state=open]:text-sidebar-accent-foreground rounded-lg pe-1 cursor-pointer"
      >
        <Avatar class="h-8 w-8 rounded-lg">
          <AvatarFallback class="rounded-lg">{{ initials }}</AvatarFallback>
        </Avatar>
        <Text variant="sm">{{ full_name }}</Text>
        <ChevronDown class="ml-auto size-4" />
      </div>
    </DropdownMenuTrigger>
    <DropdownMenuContent
      class="min-w-56 rounded-lg"
      side="bottom"
      align="end"
      :side-offset="4"
    >
      <DropdownMenuLabel class="p-0 font-normal">
        <div class="flex items-center gap-2 px-1 py-1.5 text-left text-sm">
          <Avatar class="h-8 w-8 rounded-lg">
            <AvatarFallback class="rounded-lg"> {{ initials }} </AvatarFallback>
          </Avatar>
          <div class="grid flex-1 text-left text-sm leading-tight">
            <span class="truncate font-semibold">{{ full_name }}</span>
            <span class="truncate text-xs">{{
              authStore.currentUser?.email
            }}</span>
          </div>
        </div>
      </DropdownMenuLabel>
      <DropdownMenuSeparator />
      <DropdownMenuGroup>
        <DropdownMenuItem :as="RouterLink" :to="{ name: 'user' }">
          <User />
          Ver perfil
        </DropdownMenuItem>
        <DropdownMenuSub>
          <DropdownMenuSubTrigger>
            <Sun
              class="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0"
            />
            <Moon
              class="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100"
            />
            Cambiar tema
          </DropdownMenuSubTrigger>
          <DropdownMenuPortal>
            <DropdownMenuSubContent align="start">
              <DropdownMenuItem @click="mode = 'light'"
                ><Sun /> Claro</DropdownMenuItem
              >
              <DropdownMenuItem @click="mode = 'dark'"
                ><Moon /> Oscuro</DropdownMenuItem
              >
              <DropdownMenuItem @click="mode = 'auto'"
                ><Monitor /> Sistema</DropdownMenuItem
              >
            </DropdownMenuSubContent>
          </DropdownMenuPortal>
        </DropdownMenuSub>
      </DropdownMenuGroup>
      <DropdownMenuSeparator />
      <DropdownMenuItem variant="destructive" @click="authStore.logout">
        <LogOut />
        Cerrar sesión
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>
</template>
