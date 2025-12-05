<template>
  <el-dialog
    v-model="dialogVisible"
    title="创建纯色背景"
    width="500px"
    @close="handleClose"
  >
    <el-form :model="formData" label-width="100px">
      <el-form-item label="背景颜色">
        <el-color-picker v-model="formData.color" show-alpha />
        <span class="color-value">{{ formData.color }}</span>
      </el-form-item>

      <el-form-item label="颜色预览">
        <div
          class="color-preview"
          :style="{ backgroundColor: formData.color }"
        ></div>
      </el-form-item>

      <el-form-item label="不透明度">
        <el-slider
          v-model="formData.opacity"
          :min="0"
          :max="255"
          :step="1"
          show-input
        />
      </el-form-item>

      <el-form-item label="宽度（像素）">
        <el-input-number
          v-model="formData.width"
          :min="100"
          :max="4000"
          :step="100"
          controls-position="right"
          style="width: 100%"
        />
      </el-form-item>

      <el-form-item label="高度（像素）">
        <el-input-number
          v-model="formData.height"
          :min="100"
          :max="4000"
          :step="100"
          controls-position="right"
          style="width: 100%"
        />
      </el-form-item>

      <el-form-item label="预设尺寸">
        <el-select
          v-model="presetSize"
          placeholder="选择预设尺寸"
          style="width: 100%"
          @change="handlePresetChange"
        >
          <el-option label="A4 纸张 (2480 × 3508)" value="a4" />
          <el-option label="信纸 (1000 × 1414)" value="letter" />
          <el-option label="1080P (1920 × 1080)" value="1080p" />
          <el-option label="4K (3840 × 2160)" value="4k" />
          <el-option label="正方形 (1000 × 1000)" value="square" />
        </el-select>
      </el-form-item>
    </el-form>

    <template #footer>
      <span class="dialog-footer">
        <el-button @click="handleClose">取消</el-button>
        <el-button
          type="primary"
          :loading="creating"
          @click="handleCreate"
        >
          创建背景
        </el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { createBackground } from '../api/handwriting'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['update:visible', 'created'])

const formData = ref({
  color: '#ffffff',
  width: 1000,
  height: 1414,
  opacity: 255
})

const presetSize = ref('')
const creating = ref(false)

const dialogVisible = computed({
  get: () => props.visible,
  set: (val) => emit('update:visible', val)
})

const presetSizes = {
  a4: { width: 2480, height: 3508 },
  letter: { width: 1000, height: 1414 },
  '1080p': { width: 1920, height: 1080 },
  '4k': { width: 3840, height: 2160 },
  square: { width: 1000, height: 1000 }
}

const handlePresetChange = (value) => {
  if (value && presetSizes[value]) {
    formData.value.width = presetSizes[value].width
    formData.value.height = presetSizes[value].height
  }
}

const handleCreate = async () => {
  creating.value = true
  try {
    const result = await createBackground(formData.value)
    if (result.success) {
      ElMessage.success('背景创建成功')
      emit('created', result.background_name)
      handleClose()
    } else {
      ElMessage.error(result.error || '创建失败')
    }
  } catch (error) {
    ElMessage.error(`创建失败: ${error.message}`)
  } finally {
    creating.value = false
  }
}

const handleClose = () => {
  // 重置表单
  formData.value = {
    color: '#ffffff',
    width: 1000,
    height: 1414,
    opacity: 255
  }
  presetSize.value = ''
  dialogVisible.value = false
}
</script>

<style scoped>
.color-value {
  margin-left: 10px;
  color: var(--text-secondary);
  font-family: monospace;
}

.color-preview {
  width: 100%;
  height: 80px;
  border-radius: 4px;
  border: 1px solid var(--border-base);
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.1);
}

:deep(.el-form-item) {
  margin-bottom: 20px;
}
</style>
