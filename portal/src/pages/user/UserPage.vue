<script setup lang="ts">
import { computed } from 'vue'
import { useGetCurrentUserQuery } from '@/api/auth'
import { useGetFavoriteSitesQuery } from '@/api/sites'
import Avatar from '@/components/ui/avatar/Avatar.vue'
import AvatarFallback from '@/components/ui/avatar/AvatarFallback.vue'
import ContentSection from '@/components/ContentSection.vue'
import Text from '@/components/Text.vue'

const { data: user, isLoading } = useGetCurrentUserQuery()
const favorites = useGetFavoriteSitesQuery({ perPage: 25, page: 1 })

const fullName = computed(() => {
  if (!user.value) return ''
  return `${user.value.first_name} ${user.value.last_name}`
})

const initials = computed(() => {
  if (!user.value) return ''
  return `${user.value.first_name.charAt(0)}${user.value.last_name.charAt(0)}`
})
</script>

<template>
  <div class="container mx-auto p-8">
    <div v-if="isLoading" class="text-center">
      <p>Cargando...</p>
    </div>

    <div v-else-if="user">
      <Text variant="h2" class="mb-6">Mi Perfil</Text>

      <!-- Información del perfil -->
      <div class="max-w-2xl mb-12">
        <div class="bg-card rounded-lg p-6 shadow-sm border">
          <!-- Avatar y nombre -->
          <div class="flex items-center gap-4 mb-6">
            <Avatar class="h-20 w-20 rounded-lg">
              <AvatarFallback class="rounded-lg text-2xl">
                {{ initials }}
              </AvatarFallback>
            </Avatar>
            <div>
              <h2 class="text-2xl font-semibold">{{ fullName }}</h2>
            </div>
          </div>

          <!-- Información del usuario -->
          <div class="space-y-4">
            <div>
              <h3 class="text-sm font-medium text-muted-foreground">Email</h3>
              <p class="text-base">{{ user.email }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">Nombre</h3>
              <p class="text-base">{{ user.first_name }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">Apellido</h3>
              <p class="text-base">{{ user.last_name }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">ID de Usuario</h3>
              <p class="text-base">#{{ user.id }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Sección de favoritos -->
      <div class="max-w-6xl">
        <ContentSection
          title="Mis Sitios Favoritos"
          :sites="favorites"
          :view-all-route="{ name: 'sites.index', query: { filter: 'favorites' } }"
        />
      </div>
    </div>

    <div v-else class="text-center">
      <p>Lo sentimos. No se pudo cargar la información del usuario</p>
    </div>
  </div>
</template>
