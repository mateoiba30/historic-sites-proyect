import type { Ref } from 'vue'
import type { LocationQueryValue } from 'vue-router'

import { ref, watch } from 'vue'

import { useRoute, useRouter } from 'vue-router'

export type QueryParamParser<T> = {
  toQuery: (value: T) => string | string[] | undefined
  fromQuery: (value: LocationQueryValue | LocationQueryValue[] | undefined) => T
}

export type QueryParamsSchema<T> = {
  [K in keyof T]: QueryParamParser<T[K]>
}

export interface UseQueryParamsOptions {
  /**
   * Si es true, sincroniza automáticamente los cambios en el estado con la URL
   * Si es false, requiere llamar manualmente a syncToUrl()
   */
  autoSync?: boolean

  /**
   * Si es true, reemplaza la entrada del historial en lugar de agregar una nueva
   */
  replaceHistory?: boolean
}

/**
 * Composable genérico para sincronizar estado con query params de la URL
 */
export function useQueryParams<T extends Record<string, any>>(
  schema: QueryParamsSchema<T>,
  defaultValues: T,
  options: UseQueryParamsOptions = {},
) {
  const route = useRoute()
  const router = useRouter()

  const { autoSync = false, replaceHistory = false } = options

  // Estado reactivo parseado desde la URL
  const state = ref<T>(parseFromQuery(route.query)) as Ref<T>

  /**
   * Parsea los query params de la URL al estado
   */
  function parseFromQuery(
    query: Record<string, LocationQueryValue | LocationQueryValue[]>,
  ): T {
    const parsed = {} as T

    for (const key in schema) {
      const parser = schema[key]
      parsed[key] = parser.fromQuery(query[key])
    }

    return parsed
  }

  /**
   * Convierte el estado actual a query params
   */
  function toQueryObject(
    values: T = state.value,
  ): Record<string, string | string[]> {
    const query: Record<string, string | string[]> = {}

    for (const key in schema) {
      const parser = schema[key]
      const queryValue = parser.toQuery(values[key])

      if (queryValue !== undefined) {
        query[key as string] = queryValue
      }
    }

    return query
  }

  /**
   * Sincroniza el estado actual con la URL
   */
  function syncToUrl(values: T = state.value) {
    const query = toQueryObject(values)

    const navigationMethod = replaceHistory ? router.replace : router.push

    navigationMethod({
      query,
      hash: route.hash,
    })
  }

  /**
   * Resetea el estado a los valores por defecto
   */
  function reset() {
    state.value = { ...defaultValues }
    syncToUrl(defaultValues)
  }

  /**
   * Actualiza parcialmente el estado
   */
  function update(partial: Partial<T>, sync = autoSync) {
    state.value = { ...state.value, ...partial }

    if (sync) {
      syncToUrl()
    }
  }

  /**
   * Establece el estado completo
   */
  function set(values: T, sync = autoSync) {
    state.value = { ...values }

    if (sync) {
      syncToUrl()
    }
  }

  // Sincronizar automáticamente si está habilitado
  if (autoSync) {
    watch(
      state,
      (newState) => {
        syncToUrl(newState)
      },
      { deep: true },
    )
  }

  // Sincronizar con cambios en la URL (navegación hacia atrás/adelante)
  watch(
    () => route.query,
    (newQuery) => {
      state.value = parseFromQuery(newQuery)
    },
  )

  return {
    state,
    syncToUrl,
    reset,
    update,
    set,
    toQueryObject,
  }
}

// ============================================
// PARSERS PREDEFINIDOS PARA TIPOS COMUNES
// ============================================

export const queryParsers = {
  /**
   * Parser para strings
   */
  string: (defaultValue = ''): QueryParamParser<string> => ({
    toQuery: (value) => value || undefined,
    fromQuery: (value) => {
      if (Array.isArray(value)) return value[0] || defaultValue
      return value || defaultValue
    },
  }),

  /**
   * Parser para números
   */
  number: (
    defaultValue: number | null = null,
  ): QueryParamParser<number | null> => ({
    toQuery: (value) => (value !== null ? value.toString() : undefined),
    fromQuery: (value) => {
      const str = Array.isArray(value) ? value[0] : value
      if (!str) return defaultValue
      const num = parseInt(str, 10)
      return isNaN(num) ? defaultValue : num
    },
  }),

  /**
   * Parser para números flotantes
   */
  float: (
    defaultValue: number | null = null,
  ): QueryParamParser<number | null> => ({
    toQuery: (value) => (value !== null ? value.toString() : undefined),
    fromQuery: (value) => {
      const str = Array.isArray(value) ? value[0] : value
      if (!str) return defaultValue
      const num = parseFloat(str)
      return isNaN(num) ? defaultValue : num
    },
  }),

  /**
   * Parser para booleanos
   */
  boolean: (defaultValue = false): QueryParamParser<boolean> => ({
    toQuery: (value) => (value ? 'true' : undefined),
    fromQuery: (value) => {
      if (Array.isArray(value)) return value[0] === 'true'
      return value === 'true' || defaultValue
    },
  }),

  /**
   * Parser para arrays de números
   */
  numberArray: (defaultValue: number[] = []): QueryParamParser<number[]> => ({
    toQuery: (value) =>
      value.length > 0 ? value.map((v) => v.toString()) : undefined,
    fromQuery: (value) => {
      if (!value) return defaultValue
      const arr = Array.isArray(value) ? value : [value]
      return arr.map((v) => parseInt(v || '', 10)).filter((n) => !isNaN(n))
    },
  }),

  /**
   * Parser para arrays de strings
   */
  stringArray: (defaultValue: string[] = []): QueryParamParser<string[]> => ({
    toQuery: (value) => (value.length > 0 ? value : undefined),
    fromQuery: (value) => {
      if (!value) return defaultValue

      const arr = Array.isArray(value) ? value : [value]

      // Filtra null/undefined y castea a string[]
      return arr.filter((v): v is string => typeof v === 'string')
    },
  }),

  /**
   * Parser para enums
   */
  enum: <T extends string>(
    enumValues: readonly T[],
    defaultValue: T,
  ): QueryParamParser<T> => ({
    toQuery: (value) => (value !== defaultValue ? value : undefined),
    fromQuery: (value) => {
      const str = Array.isArray(value) ? value[0] : value
      if (!str) return defaultValue
      return enumValues.includes(str as T) ? (str as T) : defaultValue
    },
  }),

  /**
   * Parser personalizado
   */
  custom: <T>(
    serialize: (value: T) => string | string[] | undefined,
    deserialize: (
      value: LocationQueryValue | LocationQueryValue[] | undefined,
    ) => T,
  ): QueryParamParser<T> => ({
    toQuery: serialize,
    fromQuery: deserialize,
  }),
}
