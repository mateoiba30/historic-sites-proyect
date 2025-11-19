<script setup lang="ts">
import { ref } from 'vue'
import { Button } from '@/components/ui/button'
import Text from '@/components/Text.vue'

interface Props {
  shortDescription: string
  fullDescription: string
}

defineProps<Props>()

const showFullDescription = ref(false)
</script>

<template>
  <section class="mb-8">
    <Text variant="h2" as="h3" class="mb-3">Descripción</Text>
    <div class="text-foreground">
      <p v-if="!showFullDescription" class="mb-2">
        {{ shortDescription }}
      </p>
      <p v-else class="mb-2">
        {{ fullDescription }}
      </p>
      <Button
        variant="link"
        class="p-0 h-auto text-sm text-primary/50"
        @click="showFullDescription = !showFullDescription"
      >
        {{ showFullDescription ? 'Ver menos' : 'Ver más' }}
      </Button>
    </div>
  </section>
</template>
