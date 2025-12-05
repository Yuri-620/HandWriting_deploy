<template>
  <el-dialog
    v-model="dialogVisible"
    title="上传 Word 文档"
    width="500px"
    @close="handleClose"
  >
    <el-upload
      ref="uploadRef"
      class="upload-demo"
      drag
      :auto-upload="false"
      :on-change="handleChange"
      :limit="1"
      accept=".docx"
    >
      <el-icon class="el-icon--upload"><upload-filled /></el-icon>
      <div class="el-upload__text">
        将 Word 文件拖到此处，或<em>点击上传</em>
      </div>
      <template #tip>
        <div class="el-upload__tip">
          只支持 .docx 格式的 Word 文档
        </div>
      </template>
    </el-upload>

    <template #footer>
      <span class="dialog-footer">
        <el-button @click="handleClose">取消</el-button>
        <el-button
          type="primary"
          :loading="uploading"
          :disabled="!selectedFile"
          @click="handleUpload"
        >
          确定上传
        </el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { UploadFilled } from '@element-plus/icons-vue'
import { uploadWord } from '../api/handwriting'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['update:visible', 'uploaded'])

const uploadRef = ref(null)
const selectedFile = ref(null)
const uploading = ref(false)

const dialogVisible = computed({
  get: () => props.visible,
  set: (val) => emit('update:visible', val)
})

const handleChange = (file) => {
  selectedFile.value = file.raw
}

const handleUpload = async () => {
  if (!selectedFile.value) {
    ElMessage.warning('请选择文件')
    return
  }

  uploading.value = true
  try {
    const result = await uploadWord(selectedFile.value)
    if (result.success) {
      ElMessage.success('Word 文档解析成功')
      emit('uploaded', result.text)
      handleClose()
    } else {
      ElMessage.error(result.error || '上传失败')
    }
  } catch (error) {
    ElMessage.error(`上传失败: ${error.message}`)
  } finally {
    uploading.value = false
  }
}

const handleClose = () => {
  selectedFile.value = null
  if (uploadRef.value) {
    uploadRef.value.clearFiles()
  }
  dialogVisible.value = false
}

// 监听对话框关闭，重置状态
watch(() => props.visible, (newVal) => {
  if (!newVal) {
    selectedFile.value = null
  }
})
</script>

<style scoped>
.upload-demo {
  width: 100%;
}

:deep(.el-upload-dragger) {
  padding: 40px;
}

:deep(.el-icon--upload) {
  font-size: 67px;
  color: var(--primary-color);
  margin-bottom: 16px;
}

:deep(.el-upload__text) {
  color: var(--text-regular);
  font-size: 14px;
}

:deep(.el-upload__text em) {
  color: var(--primary-color);
  font-style: normal;
}

:deep(.el-upload__tip) {
  font-size: 12px;
  color: var(--text-secondary);
  margin-top: 8px;
}
</style>
