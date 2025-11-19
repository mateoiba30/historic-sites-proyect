<script setup lang="ts">
import { useGetCurrentUserQuery, useLogoutMutation } from '@/api/auth'
import Avatar from '../ui/avatar/Avatar.vue'
import AvatarFallback from '../ui/avatar/AvatarFallback.vue'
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
import { ChevronDown, LogOut, User, Sun, Moon, Monitor } from 'lucide-vue-next'
import Text from '../Text.vue'
import { useColorMode } from '@vueuse/core'
import { useRouter } from 'vue-router'

const { data } = useGetCurrentUserQuery()
const { mutateAsync } = useLogoutMutation()
const router = useRouter()

const mode = useColorMode()

const full_name = `${data.value?.first_name} ${data.value?.last_name}`
const initials = `${data.value?.first_name.charAt(0)}${data.value?.last_name.charAt(0)}`

const navigateToProfile = () => {
  router.push({ name: 'user' })
}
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
    <DropdownMenuContent class="min-w-56 rounded-lg" side="bottom" align="end" :side-offset="4">
      <DropdownMenuLabel class="p-0 font-normal">
        <div class="flex items-center gap-2 px-1 py-1.5 text-left text-sm">
          <Avatar class="h-8 w-8 rounded-lg">
            <AvatarFallback class="rounded-lg"> {{ initials }} </AvatarFallback>
          </Avatar>
          <div class="grid flex-1 text-left text-sm leading-tight">
            <span class="truncate font-semibold">{{ full_name }}</span>
            <span class="truncate text-xs">{{ data?.email }}</span>
          </div>
        </div>
      </DropdownMenuLabel>
      <DropdownMenuSeparator />
      <DropdownMenuGroup>
        <DropdownMenuItem @click="navigateToProfile">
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
              <DropdownMenuItem @click="mode = 'light'"><Sun /> Claro</DropdownMenuItem>
              <DropdownMenuItem @click="mode = 'dark'"><Moon /> Oscuro</DropdownMenuItem>
              <DropdownMenuItem @click="mode = 'auto'"><Monitor /> Sistema</DropdownMenuItem>
            </DropdownMenuSubContent>
          </DropdownMenuPortal>
        </DropdownMenuSub>
      </DropdownMenuGroup>
      <DropdownMenuSeparator />
      <DropdownMenuItem variant="destructive" @click="mutateAsync">
        <LogOut />
        Cerrar sesión
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>
</template>

<!--
<template>
  <Button variant="ghost" class="py-4">
    {{ data?.first_name }} {{ data?.last_name }}
    <Avatar class="h-8 w-8 rounded-lg">
      <AvatarFallback class="rounded-lg">
        {{ data?.first_name.charAt(0) }}{{ data?.last_name.charAt(0) }}
      </AvatarFallback>
    </Avatar>
    <ChevronDown />
  </Button>
</template> -->
