<script setup lang="ts">
import { useColorMode } from '@vueuse/core'

import { Monitor, Moon, Sun } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu'

const mode = useColorMode()
</script>

<template>
  <DropdownMenu>
    <DropdownMenuTrigger as-child>
      <Button variant="ghost">
        <Sun
          class="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0"
        />
        <Moon
          class="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100"
        />
        <span class="sr-only">Cambiar tema</span>
      </Button>
    </DropdownMenuTrigger>
    <DropdownMenuContent align="end">
      <DropdownMenuItem @click="mode = 'light'"><Sun /> Claro</DropdownMenuItem>
      <DropdownMenuItem @click="mode = 'dark'"
        ><Moon /> Oscuro</DropdownMenuItem
      >
      <DropdownMenuItem @click="mode = 'auto'"
        ><Monitor /> Sistema</DropdownMenuItem
      >
    </DropdownMenuContent>
  </DropdownMenu>
</template>
