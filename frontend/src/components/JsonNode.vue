
<template>
  <div class="jn-wrap" :class="{ 'jn-root': isRoot }">
    <div class="jn-row">
      <span v-if="isComplex" class="jn-arrow" @click="collapsed = !collapsed">
        {{ collapsed ? '▸' : '▾' }}
      </span>
      <span v-else class="jn-dot">•</span>

      <template v-if="nodeKey !== null && nodeKey !== undefined">
        <template v-if="parentType === 'array'">
          <span class="jn-index">[{{ nodeKey }}]</span>
        </template>
        <template v-else>
          <input
            v-if="editingKey"
            v-model="keyInputVal"
            class="jn-key-input"
            v-focus
            @blur="commitRename"
            @keydown.enter="commitRename"
            @keydown.esc="editingKey = false"
          />
          <span v-else class="jn-key" @dblclick="startRenameKey" title="双击重命名">{{ nodeKey }}</span>
          <span class="jn-colon">:</span>
        </template>
      </template>

      <span class="jn-tag" :style="{ color: TAG_COLOR[type], background: TAG_BG[type] }">{{ typeLabel }}</span>

      <template v-if="!isComplex">
        <select class="jn-type-sel" :value="type" @change="onTypeChange($event.target.value)">
          <option v-for="t in ['string','number','boolean','null']" :key="t" :value="t">{{ t }}</option>
        </select>
        <input
          v-if="type === 'string'"
          class="jn-val-input"
          :value="value"
          @input="onLeafInput($event, 'string')"
        />
        <input
          v-else-if="type === 'number'"
          class="jn-val-input jn-val-number"
          type="number"
          :value="value"
          @input="onLeafInput($event, 'number')"
        />
        <select
          v-else-if="type === 'boolean'"
          class="jn-val-input jn-val-bool"
          :value="String(value)"
          @change="onBoolChange"
        >
          <option value="true">true</option>
          <option value="false">false</option>
        </select>
        <span v-else-if="type === 'null'" class="jn-null">null</span>
      </template>

      <div class="jn-actions">
        <button class="jn-action-btn jn-dup" @click="$emit('duplicate', { path })" title="复制">⧉</button>
        <button class="jn-action-btn jn-del" @click="$emit('delete', { path })" title="删除">🗑</button>
      </div>
    </div>

    <div v-if="isComplex && !collapsed" class="jn-children">
      <JsonNode
        v-for="([k, v]) in childEntries"
        :key="k"
        :value="v"
        :node-key="k"
        :path="[...path, k]"
        :parent-type="type"
        @update="$emit('update', $event)"
        @delete="$emit('delete', $event)"
        @rename="$emit('rename', $event)"
        @add-child="$emit('add-child', $event)"
        @duplicate="$emit('duplicate', $event)"
      />
      <div class="jn-add-row">
        <button
          v-for="t in CHILD_TYPES" :key="t"
          class="jn-add-btn"
          @click="$emit('add-child', { path, type: t })"
        >＋{{ t }}</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import JsonNode from './JsonNode.vue'

const props = defineProps({
  value:      { required: true },
  nodeKey:    { default: null },
  path:       { type: Array,   default: () => [] },
  isRoot:     { type: Boolean, default: false },
  parentType: { type: String,  default: 'object' },
})

const emit = defineEmits(['update', 'delete', 'rename', 'add-child', 'duplicate'])

const vFocus = { mounted: (el) => el.focus() }

const collapsed   = ref(false)
const editingKey  = ref(false)
const keyInputVal = ref(String(props.nodeKey ?? ''))

const getType = (v) => {
  if (v === null)        return 'null'
  if (Array.isArray(v)) return 'array'
  return typeof v
}

const type         = computed(() => getType(props.value))
const isComplex    = computed(() => type.value === 'object' || type.value === 'array')
const childEntries = computed(() => {
  if (type.value === 'array')  return props.value.map((v, i) => [i, v])
  if (type.value === 'object') return Object.entries(props.value)
  return []
})

const TAG_COLOR = {
  string: '#14532d', number: '#7c2d12', boolean: '#4c1d95',
  null:   '#374151', object: '#1e3a5f', array:   '#713f12',
}
const TAG_BG = {
  string: '#dcfce7', number: '#ffedd5', boolean: '#ede9fe',
  null:   '#f3f4f6', object: '#dbeafe', array:   '#fef3c7',
}

const typeLabel = computed(() => {
  if (type.value === 'array')  return `[${props.value.length}]`
  if (type.value === 'object') return `{${Object.keys(props.value).length}}`
  return type.value
})

const CHILD_TYPES = ['string', 'number', 'boolean', 'null', 'object', 'array']

const onTypeChange = (newType) => {
  const defaults = { string: '', number: 0, boolean: false, null: null, object: {}, array: [] }
  emit('update', { path: props.path, value: defaults[newType] })
}

const onLeafInput = (e, currentType) => {
  let v = e.target.value
  if (currentType === 'number') v = Number(v)
  emit('update', { path: props.path, value: v })
}

const onBoolChange = (e) => {
  emit('update', { path: props.path, value: e.target.value === 'true' })
}

const startRenameKey = () => {
  if (props.isRoot || props.parentType === 'array') return
  keyInputVal.value = String(props.nodeKey)
  editingKey.value  = true
}

const commitRename = () => {
  editingKey.value = false
  if (keyInputVal.value !== String(props.nodeKey)) {
    emit('rename', { path: props.path, newKey: keyInputVal.value })
  }
}
</script>

<style scoped>
.jn-wrap { font-family: 'Segoe UI', sans-serif; font-size: .9rem; }
.jn-wrap:not(.jn-root) { border-left: 2px solid #e2e8f0; margin-left: 18px; padding-left: 10px; }

.jn-row { display: flex; align-items: center; gap: 8px; padding: 5px 8px; border-radius: 8px; transition: background .1s; min-height: 36px; }
.jn-row:hover { background: rgba(16,163,127,.06); }
.jn-row:hover .jn-actions { opacity: 1; }

.jn-arrow { color: #f59e0b; font-size: .8rem; width: 16px; text-align: center; cursor: pointer; user-select: none; flex-shrink: 0; }
.jn-dot   { color: #cbd5e1; font-size: .8rem; width: 16px; text-align: center; flex-shrink: 0; }
.jn-index { font-size: .78rem; color: #f59e0b; font-weight: 700; background: #fef3c7; border-radius: 4px; padding: 1px 5px; flex-shrink: 0; }

.jn-key       { color: #0369a1; font-weight: 600; cursor: pointer; border-bottom: 1px dashed transparent; transition: .15s; white-space: nowrap; }
.jn-key:hover { border-bottom-color: #0369a1; }
.jn-key-input { color: #0369a1; font-weight: 600; background: transparent; border: none; border-bottom: 2px solid #10a37f; outline: none; font-size: .9rem; min-width: 60px; padding: 0 2px; }

.jn-colon { color: #94a3b8; flex-shrink: 0; }
.jn-tag   { font-size: .72rem; font-weight: 700; border-radius: 4px; padding: 1px 6px; flex-shrink: 0; }

.jn-type-sel        { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; color: #64748b; font-size: .78rem; padding: 2px 4px; cursor: pointer; outline: none; }
.jn-type-sel:focus  { border-color: #10a37f; }

.jn-val-input       { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; color: #1e293b; font-size: .88rem; padding: 4px 10px; outline: none; transition: .15s; min-width: 80px; max-width: 320px; }
.jn-val-input:focus { border-color: #10a37f; box-shadow: 0 0 0 3px rgba(16,163,127,.12); }
.jn-val-number { max-width: 120px; }
.jn-val-bool   { max-width: 90px; }
.jn-null { color: #94a3b8; font-style: italic; font-size: .88rem; }

.jn-actions    { margin-left: auto; display: flex; gap: 4px; opacity: 0; transition: opacity .15s; }
.jn-action-btn { background: transparent; border: none; border-radius: 6px; padding: 3px 6px; cursor: pointer; font-size: .85rem; transition: background .1s; }
.jn-action-btn:hover { background: #f1f5f9; }
.jn-del:hover        { background: #fee2e2 !important; }

.jn-add-row { display: flex; gap: 6px; flex-wrap: wrap; padding: 6px 8px 4px 28px; margin-top: 2px; }
.jn-add-btn { background: transparent; border: 1px dashed #cbd5e1; border-radius: 6px; color: #94a3b8; font-size: .75rem; padding: 2px 8px; cursor: pointer; transition: all .15s; }
.jn-add-btn:hover { border-color: #10a37f; color: #10a37f; background: #f0fdf4; }
</style>
