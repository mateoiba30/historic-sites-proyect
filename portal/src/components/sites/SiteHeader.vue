<script setup lang="ts">
import { Heart } from 'lucide-vue-next'
import Text from '@/components/Text.vue'
import { Button } from '@/components/ui/button'
import { useGetCurrentUserQuery, LOGIN_URL } from '@/api/auth'

interface Props {
  name: string
  city: string
  province: string
  conservationStatus: string
  isFavorite?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  isFavorite: false,
})

const emit = defineEmits<{
  'toggle-favorite': []
}>()

const { data: currentUser } = useGetCurrentUserQuery()

// Colores para estado de conservación
const conservationStatusColors: Record<string, string> = {
  'Bueno': 'bg-blue-500/20 text-blue-700 dark:text-blue-400 border-blue-500/50',
  'Regular': 'bg-yellow-500/20 text-yellow-700 dark:text-yellow-400 border-yellow-500/50',
  'Malo': 'bg-red-500/20 text-red-700 dark:text-red-400 border-red-500/50',
}

const getConservationStatusClass = (status: string) => {
  return conservationStatusColors[status] || conservationStatusColors['Regular']
}

const toggleFavorite = () => {
  if (!currentUser.value) {
    window.location.href = LOGIN_URL
    return
  }
  emit('toggle-favorite')
}
</script>

<template>
  <div class="mb-6">
    <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-4">
      <div class="flex-1">
        <h1 class="text-2xl sm:text-3xl font-bold text-foreground mb-2">
          {{ name }}
        </h1>
        <Text variant="muted" class="mb-3">
          {{ city }}, {{ province }}
        </Text>
        <div class="flex flex-wrap items-center gap-2">
          <span 
            :class="[
              'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border',
              getConservationStatusClass(conservationStatus)
            ]"
          >
            Estado: {{ conservationStatus }}
          </span>
        </div>
      </div>
      <!-- Botón Favorito -->
      <Button
        variant="outline"
        size="icon"
        class="shrink-0"
        @click="toggleFavorite"
        :aria-label="isFavorite ? 'Quitar de favoritos' : 'Agregar a favoritos'"
      >
        <Heart 
          :class="[
            'w-5 h-5',
            isFavorite ? 'fill-red-500 text-red-500' : ''
          ]" 
        />
      </Button>
    </div>
  </div>
</template>

