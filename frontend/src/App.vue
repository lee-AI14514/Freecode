
<template>
  <div class="app-layout">
    <aside class="chat-sidebar">
      <div class="sidebar-header">
        <div class="logo-area">
          <span class="logo-icon">🍃</span>
          <span class="logo-text"><font style="color:#10a37f;">Free</font>Code</span>
          <span class="connection-status" :class="{ connected: isConnected }">
            {{ isConnected ? '● 已连接' : '○ 连接中...' }}
          </span>
        </div>
      </div>
      <div class="sidebar-nav">
        <div class="nav-item" :class="{ active: activeMenu === 'chat' }" @click="activeMenu = 'chat'">
          <span class="nav-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 15C21 15.5304 20.7893 16.0391 20.4142 16.4142C20.0391 16.7893 19.5304 17 19 17H7L3 21V5C3 4.46957 3.21071 3.96086 3.58579 3.58579C3.96086 3.21071 4.46957 3 5 3H19C19.5304 3 20.0391 3.21071 20.4142 3.58579C20.7893 3.96086 21 4.46957 21 5V15Z"/>
            </svg>
          </span>
          <span class="nav-label"><h3>Chat</h3></span>
        </div>
        <div class="nav-item" :class="{ active: activeMenu === 'conversations' }" @click="activeMenu = 'conversations'">
          <span class="nav-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
              <polyline points="14 2 14 8 20 8"/>
              <line x1="16" y1="13" x2="8" y2="13"/>
              <line x1="16" y1="17" x2="8" y2="17"/>
              <polyline points="10 9 9 9 8 9"/>
            </svg>
          </span>
          <span class="nav-label"><h3>Conversations</h3></span>
        </div>
        <div class="nav-item" :class="{ active: activeMenu === 'model' }" @click="activeMenu = 'model'">
          <span class="nav-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="3"/>
              <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>
            </svg>
          </span>
          <span class="nav-label"><h3>Model</h3></span>
        </div>
        <div class="nav-item" :class="{ active: activeMenu === 'agents' }" @click="activeMenu = 'agents'">
          <span class="nav-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="9"  cy="7"  r="4"/>
              <path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/>
              <path d="M16 3.13a4 4 0 0 1 0 7.75"/>
              <path d="M21 21v-2a4 4 0 0 0-3-3.87"/>
            </svg>
          </span>
          <span class="nav-label"><h3>Agents</h3></span>
        </div>
      </div>
      <div class="sidebar-empty-space"></div>
    </aside>

    <!-- Chat 视图 -->
    <main class="main-chat-area" v-if="activeMenu === 'chat'">
      <div class="ai-chat">
        <header class="chat-header">
          <div class="header-left"><h2>{{ nowchat }}</h2></div>
          <div class="header-right">
            <button class="history-toggle-btn" @click="toggleHistoryDrawer">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="3" y1="6"  x2="21" y2="6"/>
                <line x1="3" y1="12" x2="21" y2="12"/>
                <line x1="3" y1="18" x2="15" y2="18"/>
                <circle cx="19" cy="18" r="3"/>
              </svg>
            </button>
          </div>
        </header>
        <div class="message-list" ref="messageContainer">
          <div v-for="msg in messages" :key="msg.id" class="message-row" :class="{ user: msg.role === 'user' }">
            <div class="bubble-wrapper">
              <div class="bubble" :class="msg.role">
                <div v-html="renderMarkdown(msg.content)"></div>
              </div>
              <div class="message-time">{{ msg.time }}</div>
            </div>
          </div>
          <div v-if="isTyping" class="message-row typing-indicator">
            <div class="bubble-wrapper">
              <div class="bubble bot typing">
                <span class="dot"></span><span class="dot"></span><span class="dot"></span>
              </div>
            </div>
          </div>
        </div>
        <footer class="input-area">
          <div class="input-container">
            <input
              type="text"
              v-model="inputText"
              placeholder="输入消息… (回车发送)"
              class="message-input"
              @keydown.enter.prevent="handleSend"
              :disabled="isTyping"
            />
            <button class="send-btn" @click="handleSend" :disabled="!inputText.trim() || isTyping">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="22" y1="2" x2="11" y2="13"/>
                <polygon points="22 2 15 22 11 13 2 9 22 2"/>
              </svg>
            </button>
          </div>
        </footer>
      </div>

      <transition name="drawer-slide">
        <div v-if="showDrawer" class="history-drawer">
          <div class="drawer-header">
            <h3>对话历史</h3>
            <button class="close-drawer-btn" @click="showDrawer = false">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                <line x1="18" y1="6"  x2="6"  y2="18"/>
                <line x1="6"  y1="6"  x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div class="drawer-content">
            <div v-if="loadingConversations" class="loading-hint">加载中...</div>
            <div v-else class="history-list">
              <div
                v-for="conv in conversations" :key="conv.id"
                class="history-item" :class="{ active: currentConversationId === conv.id }"
                @click="onDrawerItemClick(conv)"
              >
                <div class="history-item-title">{{ conv.title }}</div>
                <div class="history-item-date">{{ conv.date }}</div>
              </div>
              <div v-if="!conversations.length" class="empty-hint">暂无历史对话</div>
            </div>
          </div>
        </div>
      </transition>
      <div v-if="showDrawer" class="drawer-backdrop" @click="showDrawer = false"></div>
    </main>

    <!-- Conversations 管理视图 -->
    <div class="main-chat-area model-view" v-if="activeMenu === 'conversations'">
      <div class="json-editor-panel">
        <div class="je-toolbar">
          <div class="je-toolbar-left">
            <span class="je-title">对话管理</span>
            <span class="je-hint">已有对话不可修改配置，可添加新对话</span>
          </div>
          <div class="je-toolbar-right">
            <button class="je-btn je-btn-primary" @click="showAddConvModal = true">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              新建对话
            </button>
          </div>
        </div>

        <div class="je-tree-area">
          <div v-if="convJsonLoading" class="je-empty">
            <span class="je-loading-spinner"></span> 加载中…
          </div>
          <div v-else-if="Object.keys(convJson).length === 0" class="je-empty">
            暂无对话，点击右上角新建
          </div>
          <table v-else class="conv-table">
            <thead>
              <tr>
                <th>对话名称</th>
                <th>使用的 Agent</th>
                <th>消息数</th>
                <th>操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(val, name) in convJson" :key="name">
                <td class="conv-name">{{ name }}</td>
                <td class="conv-agent">
                  <span class="agent-badge">{{ val.agent || '未指定' }}</span>
                </td>
                <td class="conv-count">{{ Array.isArray(val.chat) ? val.chat.length : 0 }} 条</td>
                <td class="conv-actions">
                  <button class="conv-delete-btn" @click="confirmDeleteConv(name)">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <polyline points="3 6 5 6 21 6"/>
                      <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/>
                      <path d="M10 11v6"/>
                      <path d="M14 11v6"/>
                      <path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
                    </svg>
                    删除
                  </button>
                </td>
              </tr>
            </tbody>
          </table>

        </div>
      </div>

      <!-- 新建对话弹窗 -->
      <div v-if="showAddConvModal" class="je-modal-backdrop" @click.self="closeAddConvModal">
        <div class="je-modal">
          <div class="je-modal-header">
            <span>新建对话</span>
            <button class="je-modal-close" @click="closeAddConvModal">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                <line x1="18" y1="6"  x2="6"  y2="18"/>
                <line x1="6"  y1="6"  x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div class="je-modal-body add-conv-body">
            <div class="form-group">
              <label>对话名称</label>
              <input
                v-model="newConvName"
                type="text"
                class="form-input"
                placeholder="例如：my_project"
                @keydown.enter="submitAddConv"
              />
              <span v-if="newConvNameError" class="form-error">{{ newConvNameError }}</span>
            </div>
            <div class="form-group">
              <label>使用的 Agent</label>
              <select v-model="newConvAgent" class="form-input">
                <option value="">-- 请选择 Agent --</option>
                <option v-for="agentName in agentNames" :key="agentName" :value="agentName">{{ agentName }}</option>
              </select>
              <span v-if="newConvAgentError" class="form-error">{{ newConvAgentError }}</span>
            </div>
          </div>
          <div class="je-modal-footer">
            <button class="je-btn je-btn-primary" @click="submitAddConv">确认添加</button>
            <button class="je-btn je-btn-ghost" @click="closeAddConvModal">取消</button>
          </div>
        </div>
      </div>

      <transition name="toast-fade">
        <div v-if="toastMsg" class="je-toast">{{ toastMsg }}</div>
      </transition>
    </div>

    <!-- 删除确认弹窗 -->
    <div v-if="showDeleteConvModal" class="je-modal-backdrop" @click.self="showDeleteConvModal = false">
      <div class="je-modal je-modal-sm">
        <div class="je-modal-header">
          <span>确认删除</span>
          <button class="je-modal-close" @click="showDeleteConvModal = false">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
          </button>
        </div>
        <div class="je-modal-body delete-confirm-body">
          <p>确定要删除对话 <strong>「{{ pendingDeleteName }}」</strong> 吗？</p>
          <p class="delete-warn">此操作不可撤销，该对话的所有消息记录将被永久删除。</p>
        </div>
        <div class="je-modal-footer">
          <button class="je-btn je-btn-danger" @click="executeDeleteConv">确认删除</button>
          <button class="je-btn je-btn-ghost" @click="showDeleteConvModal = false">取消</button>
        </div>
      </div>
    </div>


    <!-- Model 视图 -->
    <div class="main-chat-area model-view" v-if="activeMenu === 'model'">
      <div class="json-editor-panel">
        <div class="je-toolbar">
          <div class="je-toolbar-left">
            <span class="je-title">模型配置</span>
            <span class="je-hint">双击键名可重命名，点击值可编辑</span>
          </div>
          <div class="je-toolbar-right">
            <button class="je-btn je-btn-ghost" :disabled="modelLoading" @click="addRootKey('object')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              对象
            </button>
            <button class="je-btn je-btn-ghost" :disabled="modelLoading" @click="addRootKey('array')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              数组
            </button>
            <button class="je-btn je-btn-ghost" :disabled="modelLoading" @click="addRootKey('string')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              字段
            </button>
            <div class="je-divider"></div>
            <button class="je-btn je-btn-secondary" :disabled="modelLoading" @click="showRawModal = true">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>
              </svg>
              查看 JSON
            </button>
            <button class="je-btn je-btn-primary" :disabled="modelLoading" @click="confirmChanges">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/><polyline points="7 3 7 8 15 8"/>
              </svg>
              保存配置
            </button>
          </div>
        </div>
        <div class="je-tree-area">
          <div v-if="modelLoading" class="je-empty">
            <span class="je-loading-spinner"></span> 加载配置中…
          </div>
          <div v-else-if="Object.keys(modelJson).length === 0" class="je-empty">
            暂无配置，请点击上方按钮添加字段
          </div>
          <JsonNode
            v-else
            :value="modelJson"
            :path="[]"
            :is-root="true"
            @update="handleNodeUpdate"
            @delete="handleNodeDelete"
            @rename="handleNodeRename"
            @add-child="handleAddChild"
            @duplicate="handleDuplicate"
          />
        </div>
      </div>
      <div v-if="showRawModal" class="je-modal-backdrop" @click.self="showRawModal = false">
        <div class="je-modal">
          <div class="je-modal-header">
            <span>JSON 预览</span>
            <button class="je-modal-close" @click="showRawModal = false">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                <line x1="18" y1="6"  x2="6"  y2="18"/>
                <line x1="6"  y1="6"  x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <pre class="je-modal-body">{{ JSON.stringify(modelJson, null, 2) }}</pre>
          <div class="je-modal-footer">
            <button class="je-btn je-btn-secondary" @click="copyRaw(modelJson)">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
              </svg>
              复制
            </button>
            <button class="je-btn je-btn-ghost" @click="showRawModal = false">关闭</button>
          </div>
        </div>
      </div>
      <transition name="toast-fade">
        <div v-if="toastMsg" class="je-toast">{{ toastMsg }}</div>
      </transition>
    </div>

    <!-- Agents 视图 -->
    <div class="main-chat-area model-view" v-if="activeMenu === 'agents'">
      <div class="json-editor-panel">
        <div class="je-toolbar">
          <div class="je-toolbar-left">
            <span class="je-title">Agents 配置</span>
            <span class="je-hint">双击键名可重命名，点击值可编辑</span>
          </div>
          <div class="je-toolbar-right">
            <button class="je-btn je-btn-ghost" :disabled="agentsLoading" @click="addAgentsRootKey('object')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              对象
            </button>
            <button class="je-btn je-btn-ghost" :disabled="agentsLoading" @click="addAgentsRootKey('array')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              数组
            </button>
            <button class="je-btn je-btn-ghost" :disabled="agentsLoading" @click="addAgentsRootKey('string')">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
              字段
            </button>
            <div class="je-divider"></div>
            <button class="je-btn je-btn-secondary" :disabled="agentsLoading" @click="showAgentsRawModal = true">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>
              </svg>
              查看 JSON
            </button>
            <button class="je-btn je-btn-primary" :disabled="agentsLoading" @click="confirmAgentsChanges">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/><polyline points="7 3 7 8 15 8"/>
              </svg>
              保存配置
            </button>
          </div>
        </div>
        <div class="je-tree-area">
          <div v-if="agentsLoading" class="je-empty">
            <span class="je-loading-spinner"></span> 加载配置中…
          </div>
          <div v-else-if="isAgentsEmpty" class="je-empty">
            暂无配置，请点击上方按钮添加字段
          </div>
          <JsonNode
            v-else
            :value="agentsJson"
            :path="[]"
            :is-root="true"
            @update="handleAgentsNodeUpdate"
            @delete="handleAgentsNodeDelete"
            @rename="handleAgentsNodeRename"
            @add-child="handleAgentsAddChild"
            @duplicate="handleAgentsDuplicate"
          />
        </div>
      </div>

      <div v-if="showAgentsRawModal" class="je-modal-backdrop" @click.self="showAgentsRawModal = false">
        <div class="je-modal">
          <div class="je-modal-header">
            <span>Agents JSON 预览</span>
            <button class="je-modal-close" @click="showAgentsRawModal = false">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                <line x1="18" y1="6"  x2="6"  y2="18"/>
                <line x1="6"  y1="6"  x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <pre class="je-modal-body">{{ JSON.stringify(agentsJson, null, 2) }}</pre>
          <div class="je-modal-footer">
            <button class="je-btn je-btn-secondary" @click="copyRaw(agentsJson)">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
              </svg>
              复制
            </button>
            <button class="je-btn je-btn-ghost" @click="showAgentsRawModal = false">关闭</button>
          </div>
        </div>
      </div>

      <transition name="toast-fade">
        <div v-if="toastMsg" class="je-toast">{{ toastMsg }}</div>
      </transition>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted, onUnmounted, watch, computed } from 'vue'
import { marked } from 'marked'
import DOMPurify from 'dompurify'
import JsonNode from './components/JsonNode.vue'

// ════ 通用工具 ════
const getByPath = (obj, path) => {
  let cur = obj
  for (const k of path) { if (cur == null) return undefined; cur = cur[k] }
  return cur
}
const setByPath = (obj, path, val) => {
  const clone = JSON.parse(JSON.stringify(obj))
  let cur = clone
  for (let i = 0; i < path.length - 1; i++) cur = cur[path[i]]
  cur[path[path.length - 1]] = val
  return clone
}
const deleteByPath = (obj, path) => {
  const clone = JSON.parse(JSON.stringify(obj))
  let cur = clone
  for (let i = 0; i < path.length - 1; i++) cur = cur[path[i]]
  const key = path[path.length - 1]
  if (Array.isArray(cur)) cur.splice(key, 1)
  else delete cur[key]
  return clone
}
const renameKey = (obj, path, newKey) => {
  const clone      = JSON.parse(JSON.stringify(obj))
  const parentPath = path.slice(0, -1)
  const oldKey     = path[path.length - 1]
  let parent = clone
  for (const k of parentPath) parent = parent[k]
  const rebuilt = {}
  for (const k of Object.keys(parent)) rebuilt[k === oldKey ? newKey : k] = parent[k]
  if (parentPath.length === 0) return rebuilt
  let target = clone
  for (let i = 0; i < parentPath.length - 1; i++) target = target[parentPath[i]]
  target[parentPath[parentPath.length - 1]] = rebuilt
  return clone
}
const makeAddChild = (jsonRef) => ({ path, type }) => {
  const defaults = { string: '', number: 0, boolean: false, null: null, object: {}, array: [] }
  const clone    = JSON.parse(JSON.stringify(jsonRef.value))
  const target   = path.length === 0 ? clone : getByPath(clone, path)
  if (Array.isArray(target)) {
    target.push(defaults[type])
  } else {
    let key = 'new_key', i = 1
    while (key in target) key = `new_key_${i++}`
    target[key] = defaults[type]
  }
  jsonRef.value = clone
}

// ════ Toast ════
const toastMsg  = ref('')
const showToast = (msg) => {
  toastMsg.value = msg
  setTimeout(() => { toastMsg.value = '' }, 2500)
}

// ════ Model JSON 状态 ════
const modelJson    = ref({})
const modelLoading = ref(false)
const showRawModal = ref(false)

const handleNodeUpdate  = ({ path, value }) => { if (path.length === 0) { modelJson.value = value; return } modelJson.value = setByPath(modelJson.value, path, value) }
const handleNodeDelete  = ({ path })        => { modelJson.value = deleteByPath(modelJson.value, path) }
const handleNodeRename  = ({ path, newKey }) => { if (!newKey.trim()) return; modelJson.value = renameKey(modelJson.value, path, newKey) }
const handleAddChild    = makeAddChild(modelJson)
const handleDuplicate   = ({ path }) => {
  const val        = JSON.parse(JSON.stringify(getByPath(modelJson.value, path)))
  const clone      = JSON.parse(JSON.stringify(modelJson.value))
  const parentPath = path.slice(0, -1)
  const key        = path[path.length - 1]
  const parent     = parentPath.length === 0 ? clone : getByPath(clone, parentPath)
  if (Array.isArray(parent)) parent.splice(Number(key) + 1, 0, val)
  else { let nk = `${key}_copy`, i = 1; while (nk in parent) nk = `${key}_copy${i++}`; parent[nk] = val }
  modelJson.value = clone
  showToast('已复制节点')
}
const addRootKey    = (type) => handleAddChild({ path: [], type })
const confirmChanges = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) { alert('连接已断开，无法保存'); return }
  ws.value.send(JSON.stringify({ action: 'ModelSet', data: modelJson.value }))
  showToast('配置已保存')
}

// ════ Agents JSON 状态 ════
const agentsJson        = ref({})
const agentsLoading     = ref(false)
const showAgentsRawModal = ref(false)
const isAgentsEmpty     = computed(() => {
  if (Array.isArray(agentsJson.value)) return agentsJson.value.length === 0
  return Object.keys(agentsJson.value).length === 0
})

const handleAgentsNodeUpdate = ({ path, value }) => { if (path.length === 0) { agentsJson.value = value; return } agentsJson.value = setByPath(agentsJson.value, path, value) }
const handleAgentsNodeDelete = ({ path })        => { agentsJson.value = deleteByPath(agentsJson.value, path) }
const handleAgentsNodeRename = ({ path, newKey }) => { if (!newKey.trim()) return; agentsJson.value = renameKey(agentsJson.value, path, newKey) }
const handleAgentsAddChild   = makeAddChild(agentsJson)
const handleAgentsDuplicate  = ({ path }) => {
  const val        = JSON.parse(JSON.stringify(getByPath(agentsJson.value, path)))
  const clone      = JSON.parse(JSON.stringify(agentsJson.value))
  const parentPath = path.slice(0, -1)
  const key        = path[path.length - 1]
  const parent     = parentPath.length === 0 ? clone : getByPath(clone, parentPath)
  if (Array.isArray(parent)) parent.splice(Number(key) + 1, 0, val)
  else { let nk = `${key}_copy`, i = 1; while (nk in parent) nk = `${key}_copy${i++}`; parent[nk] = val }
  agentsJson.value = clone
  showToast('已复制节点')
}
const addAgentsRootKey    = (type) => handleAgentsAddChild({ path: [], type })
const confirmAgentsChanges = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) { alert('连接已断开，无法保存'); return }
  ws.value.send(JSON.stringify({ action: 'SaveAgentsConfig', data: agentsJson.value }))
  showToast('Agents 配置已保存')
}

// ════ Conversation 管理状态 ════
const convJson        = ref({})
const convJsonLoading = ref(false)
const showAddConvModal = ref(false)
const newConvName     = ref('')
const newConvAgent    = ref('')
const newConvNameError  = ref('')
const newConvAgentError = ref('')


// ════ 删除对话 ════
const showDeleteConvModal = ref(false)
const pendingDeleteName   = ref('')

const confirmDeleteConv = (name) => {
  pendingDeleteName.value   = name
  showDeleteConvModal.value = true
}

const executeDeleteConv = () => {
  const name    = pendingDeleteName.value
  const updated = JSON.parse(JSON.stringify(convJson.value))
  delete updated[name]

  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) {
    alert('连接已断开，无法删除')
    return
  }
  ws.value.send(JSON.stringify({ action: 'SetConversation', data: updated }))

  // 乐观更新本地
  convJson.value            = updated
  showDeleteConvModal.value = false
  pendingDeleteName.value   = ''
  showToast(`对话 "${name}" 已删除`)
}


// 从 agentsJson 提取 agent 名称列表
const agentNames = computed(() => {
  if (Array.isArray(agentsJson.value)) return agentsJson.value.map(a => a.name).filter(Boolean)
  return Object.keys(agentsJson.value)
})

const requestConvJson = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  convJsonLoading.value = true
  ws.value.send(JSON.stringify({ action: 'GetConversationJson' }))
}

const closeAddConvModal = () => {
  showAddConvModal.value  = false
  newConvName.value       = ''
  newConvAgent.value      = ''
  newConvNameError.value  = ''
  newConvAgentError.value = ''
}

const submitAddConv = () => {
  newConvNameError.value  = ''
  newConvAgentError.value = ''
  let valid = true

  const name = newConvName.value.trim()
  if (!name) {
    newConvNameError.value = '请输入对话名称'
    valid = false
  } else if (name in convJson.value) {
    newConvNameError.value = '对话名称已存在'
    valid = false
  }

  if (!newConvAgent.value) {
    newConvAgentError.value = '请选择 Agent'
    valid = false
  }

  if (!valid) return

  // 构建新的完整 conversation.json
  const updated = JSON.parse(JSON.stringify(convJson.value))
  updated[name] = { agent: newConvAgent.value, chat: [] }

  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) { alert('连接已断开'); return }
  ws.value.send(JSON.stringify({ action: 'SetConversation', data: updated }))

  // 乐观更新本地
  convJson.value = updated
  showToast(`对话 "${name}" 已创建`)
  closeAddConvModal()
}

// ════ 通用复制 ════
const copyRaw = (json) => {
  navigator.clipboard.writeText(JSON.stringify(json, null, 2)).then(() => showToast('已复制到剪贴板'))
}

// ════ 聊天状态 ════
const getCurrentTime = () => {
  const now = new Date()
  return `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}`
}

const messages         = ref([{ id: 1, role: 'bot', content: '当前会话不可用，请在左侧选择会话或添加新对话', time: getCurrentTime() }])
const inputText        = ref('')
const isTyping         = ref(false)
const messageContainer = ref(null)
let nextId = 2
const generateId = () => nextId++
const nowchat    = ref('Welcome')

const ws                  = ref(null)
const isConnected         = ref(false)
const reconnectAttempts   = ref(0)
const MAX_RECONNECT_DELAY = 30000

const conversations         = ref([])
const loadingConversations  = ref(false)
const loadingMessages       = ref(false)
const currentConversationId = ref(null)
const showDrawer            = ref(false)
const activeMenu            = ref('chat')

const scrollToBottom = async () => {
  await nextTick()
  if (messageContainer.value) messageContainer.value.scrollTop = messageContainer.value.scrollHeight
}

const renderMarkdown = (text) => {
  if (!text) return ''
  let rawHtml = marked.parse(text, { breaks: false, gfm: true })
  rawHtml = rawHtml.slice(0, -1)
  if (rawHtml.startsWith('<p>'))  rawHtml = rawHtml.substring(3)
  if (rawHtml.endsWith('</p>')) rawHtml = rawHtml.slice(0, -4)
  return DOMPurify.sanitize(rawHtml)
}

const requestConversations = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  loadingConversations.value = true
  ws.value.send(JSON.stringify({ action: 'list_conversations' }))
}

const requestConversationMessages = (convId) => {
  const conv = conversations.value.find(c => c.id === convId)
  nowchat.value = conv?.title || convId
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  loadingMessages.value       = true
  currentConversationId.value = convId
  ws.value.send(JSON.stringify({ action: 'get_messages', conv_id: convId }))
}

const requestModelConfig = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  modelLoading.value = true
  modelJson.value    = {}
  ws.value.send(JSON.stringify({ action: 'ModelList' }))
}

const requestAgentsConfig = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  agentsLoading.value = true
  agentsJson.value    = {}
  ws.value.send(JSON.stringify({ action: 'GetAgentsConfig' }))
}

const connectWebSocket = () => {
  if (ws.value && (ws.value.readyState === WebSocket.OPEN || ws.value.readyState === WebSocket.CONNECTING)) {
    ws.value.close()
  }
  ws.value = new WebSocket('ws://localhost:8000/ws')

  ws.value.onopen = () => {
    isConnected.value       = true
    reconnectAttempts.value = 0
    requestConversations()
    requestModelConfig()
    requestAgentsConfig()  // 连接时也加载 agents，方便新建对话时选择
  }

  ws.value.onmessage = (event) => {
    try {
      const msg = JSON.parse(event.data)

      if (msg.type === 'ModelList') {
        modelJson.value    = msg.data || {}
        modelLoading.value = false
        return
      }
      if (msg.type === 'AgentsConfig') {
        agentsJson.value    = msg.data || {}
        agentsLoading.value = false
        return
      }
      if (msg.type === 'ConversationJson') {
        convJson.value        = msg.data || {}
        convJsonLoading.value = false
        return
      }
      if (msg.type === 'SetConversationResult') {
        if (!msg.success) showToast('保存失败：' + (msg.message || '未知错误'))
        return
      }
      if (msg.type === 'conversations_list') {
        loadingConversations.value = false
        conversations.value = msg.data.map(conv => ({ ...conv, date: conv.date || '' }))
        return
      }
      if (msg.type === 'messages') {
        loadingMessages.value = false
        const loaded = msg.data.map((item, i) => ({
          id:      i + 1,
          role:    item.role,
          content: item.content,
          time:    item.timestamp
            ? new Date(item.timestamp).toLocaleTimeString('zh-CN', { hour12: false, hour: '2-digit', minute: '2-digit' })
            : getCurrentTime(),
        }))
        messages.value = loaded.length ? loaded : [{ id: 1, role: 'bot', content: '你好！', time: getCurrentTime() }]
        nextId = messages.value.length + 1
        scrollToBottom()
        return
      }
      if (msg.type === 'chat_response') {
        isTyping.value = false
        messages.value.push({ id: generateId(), role: 'bot', content: msg.content, time: getCurrentTime() })
        scrollToBottom()
        return
      }
      if (msg.error) {
        console.error('服务端错误:', msg.error)
        loadingConversations.value = false
        loadingMessages.value      = false
        modelLoading.value         = false
        agentsLoading.value        = false
        convJsonLoading.value      = false
      }
    } catch {
      isTyping.value = false
      messages.value.push({ id: generateId(), role: 'bot', content: event.data, time: getCurrentTime() })
      scrollToBottom()
    }
  }

  ws.value.onerror = () => {
    isTyping.value             = false
    loadingConversations.value = false
    modelLoading.value         = false
    agentsLoading.value        = false
    convJsonLoading.value      = false
  }

  ws.value.onclose = () => {
    isConnected.value = false
    isTyping.value    = false
    const delay = Math.min(1000 * (2 ** reconnectAttempts.value), MAX_RECONNECT_DELAY)
    reconnectAttempts.value++
    setTimeout(connectWebSocket, delay)
  }
}

const handleSend = async () => {
  const text = inputText.value.trim()
  if (!text || !ws.value || ws.value.readyState !== WebSocket.OPEN || isTyping.value) return
  messages.value.push({ id: generateId(), role: 'user', content: text, time: getCurrentTime() })
  ws.value.send(text)
  inputText.value = ''
  await scrollToBottom()
  isTyping.value = true
}

const toggleHistoryDrawer = () => {
  if (!ws.value || ws.value.readyState !== WebSocket.OPEN) return
  requestConversations()
  showDrawer.value = !showDrawer.value
}

const onDrawerItemClick = (conv) => {
  if (loadingMessages.value) return
  requestConversationMessages(conv.id)
  showDrawer.value = false
}

watch(activeMenu, (val) => {
  if (val === 'model'         && ws.value && ws.value.readyState === WebSocket.OPEN) requestModelConfig()
  if (val === 'agents'        && ws.value && ws.value.readyState === WebSocket.OPEN) requestAgentsConfig()
  if (val === 'conversations' && ws.value && ws.value.readyState === WebSocket.OPEN) {
    requestConvJson()
    requestAgentsConfig()  // 确保 agent 列表是最新的
  }
})
watch(messages, () => scrollToBottom(), { deep: true })

onMounted(connectWebSocket)
onUnmounted(() => { if (ws.value) ws.value.close() })
</script>


<style scoped>
:global(html), :global(body), :global(#app) { margin: 0; padding: 0; width: 100%; height: 100%; overflow: hidden; }
* { margin: 0; padding: 0; box-sizing: border-box; }

.app-layout { display: flex; width: 100%; height: 100vh; overflow: hidden; background: #f9fafc; }

/* ── 侧边栏 ── */
.chat-sidebar { width: 280px; background: #fff; border-right: 1px solid #eef2f6; display: flex; flex-direction: column; flex-shrink: 0; z-index: 10; }
.sidebar-header { padding: 20px 16px 0; border-bottom: 1px solid #edf2f7; }
.logo-area { display: flex; align-items: center; gap: 12px; margin-bottom: 20px; }
.logo-icon { width: 44px; height: 44px; display: flex; align-items: center; justify-content: center; background: linear-gradient(145deg,#f0fdf4,#e6f7ec); border-radius: 14px; flex-shrink: 0; font-size: 1.6rem; }
.logo-text { font-size: 1.4rem; font-weight: 700; background: linear-gradient(135deg,#1e293b,#2d3a4e); background-clip: text; color: transparent; }
.connection-status { font-size: .7rem; color: #94a3b8; }
.connection-status.connected { color: #10a37f; }
.sidebar-empty-space { flex: 1; }
.sidebar-nav { padding: 24px 16px; display: flex; flex-direction: column; gap: 8px; }
.nav-item { display: flex; align-items: center; gap: 12px; padding: 17px 14px; border-radius: 14px; border: 1px solid #e2e8f0; background: #fff; cursor: pointer; transition: all .2s; color: #475569; }
.nav-item.active { background: #e6f7ec; border-color: #10a37f; color: #10a37f; }
.nav-icon { display: flex; align-items: center; justify-content: center; }

/* ── 主区域 ── */
.main-chat-area { flex: 1; display: flex; flex-direction: column; min-width: 0; background: #f9fafc; overflow: hidden; }

/* ── 聊天 ── */
.ai-chat { display: flex; flex-direction: column; width: 100%; height: 100%; overflow: hidden; }
.chat-header { height: 70px; display: flex; align-items: center; justify-content: space-between; padding: 16px 25px; background: #fff; border-bottom: 1px solid #edf2f7; }
.header-left h2 { font-size: 1.25rem; font-weight: 600; color: #1e293b; }
.history-toggle-btn { background: transparent; border: none; width: 40px; height: 40px; border-radius: 12px; display: flex; align-items: center; justify-content: center; cursor: pointer; color: #64748b; transition: all .15s; }
.history-toggle-btn:hover { background: #f1f5f9; color: #1e293b; }
.message-list { flex: 1; overflow-y: auto; padding: 24px; display: flex; flex-direction: column; gap: 20px; }
.message-row { display: flex; align-items: flex-end; gap: 12px; }
.message-row.user { flex-direction: row-reverse; }
.bubble-wrapper { max-width: 78%; }
.bubble { padding: 14px 18px; border-radius: 20px; line-height: 1.5; font-size: .95rem; }
.bubble.bot  { background: #fff; border: 1px solid #e9eef4; border-bottom-left-radius: 6px; }
.bubble.user { background: #d9ecff; border: 1px solid #bdd9ff; border-bottom-right-radius: 6px; }
.message-time { font-size: .7rem; color: #64748b; margin-top: 2px; }
.typing-indicator .bubble.typing { padding: 12px 18px; display: flex; gap: 6px; }
.dot { width: 8px; height: 8px; background: #94a3b8; border-radius: 50%; animation: typingPulse 1.4s infinite; }
.dot:nth-child(2) { animation-delay: .2s; }
.dot:nth-child(3) { animation-delay: .4s; }
@keyframes typingPulse { 0%,60%,100%{ transform: translateY(0); opacity: .5; } 30%{ transform: translateY(-6px); opacity: 1; } }
.input-area { background: #fff; border-top: 1px solid #eef2f6; padding: 16px 24px 20px; }
.input-container { display: flex; align-items: center; gap: 12px; background: #f8fafc; border-radius: 48px; padding: 6px 6px 6px 20px; border: 1px solid #e2e8f0; }
.message-input { flex: 1; border: none; background: transparent; padding: 12px 0; font-size: .95rem; outline: none; }
.send-btn { background: #10a37f; border: none; width: 46px; height: 46px; border-radius: 40px; display: flex; align-items: center; justify-content: center; color: #fff; cursor: pointer; transition: all .2s; flex-shrink: 0; }
.send-btn:hover:not(:disabled) { background: #0d9240; }
.send-btn:disabled { opacity: .5; cursor: not-allowed; }

/* ── 历史抽屉 ── */
.history-drawer { position: absolute; top: 0; right: 0; bottom: 0; width: 300px; background: #fff; box-shadow: -4px 0 16px rgba(0,0,0,.05); z-index: 20; border-left: 1px solid #eef2f6; }
.drawer-header { padding: 20px 16px; border-bottom: 1px solid #edf2f7; display: flex; justify-content: space-between; align-items: center; }
.drawer-header h3 { font-size: 1rem; font-weight: 600; color: #1e293b; }
.close-drawer-btn { background: transparent; border: none; cursor: pointer; color: #94a3b8; display: flex; align-items: center; justify-content: center; width: 32px; height: 32px; border-radius: 8px; transition: all .15s; }
.close-drawer-btn:hover { background: #f1f5f9; color: #1e293b; }
.drawer-backdrop { position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,.1); z-index: 15; }
.drawer-slide-enter-active, .drawer-slide-leave-active { transition: transform .25s ease; }
.drawer-slide-enter-from, .drawer-slide-leave-to { transform: translateX(100%); }
.history-list { padding: 16px 12px; display: flex; flex-direction: column; gap: 8px; }
.history-item { padding: 10px 14px; background: #f8fafc; border-radius: 14px; cursor: pointer; transition: all .15s; }
.history-item:hover { background: #f1f5f9; }
.history-item.active { background: #e6f7ec; border: 1px solid #10a37f; }
.history-item-title { font-size: .9rem; font-weight: 600; color: #1e293b; }
.history-item-date  { font-size: .75rem; color: #94a3b8; margin-top: 2px; }
.empty-hint   { color: #94a3b8; font-size: .85rem; text-align: center; padding: 20px 0; }
.loading-hint { color: #94a3b8; font-size: .85rem; text-align: center; padding: 20px 0; }

/* ── Conversation 表格 ── */
.conv-table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 14px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,.05); }
.conv-table thead tr { background: #f1f5f9; }
.conv-table th { padding: 14px 20px; text-align: left; font-size: .8rem; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: .05em; border-bottom: 1px solid #e2e8f0; }
.conv-table td { padding: 14px 20px; border-bottom: 1px solid #f1f5f9; font-size: .92rem; color: #1e293b; }
.conv-table tbody tr:last-child td { border-bottom: none; }
.conv-table tbody tr:hover td { background: #f8fafc; }
.conv-name { font-weight: 600; }
.conv-count { color: #94a3b8; font-size: .85rem; }
.agent-badge { display: inline-block; background: #e6f7ec; color: #10a37f; border-radius: 20px; padding: 3px 12px; font-size: .8rem; font-weight: 600; border: 1px solid #a7f3d0; }

/* ── 新建对话表单 ── */
.add-conv-body { display: flex; flex-direction: column; gap: 20px; background: #f8fafc; }
.form-group { display: flex; flex-direction: column; gap: 6px; }
.form-group label { font-size: .85rem; font-weight: 600; color: #475569; }
.form-input { padding: 10px 14px; border: 1px solid #e2e8f0; border-radius: 10px; font-size: .92rem; color: #1e293b; background: #fff; outline: none; transition: border-color .15s; width: 100%; }
.form-input:focus { border-color: #10a37f; }
.form-error { font-size: .78rem; color: #ef4444; }

/* ── Model / Agents 视图 ── */
.model-view { position: relative; overflow: hidden; }
.json-editor-panel { display: flex; flex-direction: column; height: 100%; background: #f9fafc; }

.je-toolbar { display: flex; align-items: center; justify-content: space-between; padding: 14px 24px; background: #fff; border-bottom: 1px solid #eef2f6; flex-shrink: 0; gap: 12px; flex-wrap: wrap; }
.je-toolbar-left  { display: flex; align-items: center; gap: 16px; }
.je-toolbar-right { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.je-title { font-size: 1.15rem; font-weight: 700; color: #1e293b; }
.je-hint  { font-size: .75rem; color: #94a3b8; }
.je-divider { width: 1px; height: 20px; background: #e2e8f0; margin: 0 4px; }

.je-btn { border: none; border-radius: 20px; padding: 7px 14px; font-size: .85rem; font-weight: 600; cursor: pointer; transition: all .15s; display: flex; align-items: center; gap: 5px; }
.je-btn:disabled { opacity: .45; cursor: not-allowed; }
.je-btn:active { transform: scale(.97); }
.je-btn-primary         { background: #10a37f; color: #fff; }
.je-btn-primary:hover   { background: #0d9240; }
.je-btn-secondary       { background: #e6f7ec; color: #10a37f; border: 1px solid #a7f3d0; }
.je-btn-secondary:hover { background: #d1fae5; }
.je-btn-ghost           { background: #f1f5f9; color: #475569; }
.je-btn-ghost:hover     { background: #e2e8f0; }

.je-tree-area { flex: 1; overflow-y: auto; padding: 20px 28px; }
.je-empty { color: #94a3b8; font-size: .9rem; text-align: center; padding: 60px 0; display: flex; align-items: center; justify-content: center; gap: 8px; }

.je-loading-spinner { display: inline-block; width: 16px; height: 16px; border: 2px solid #e2e8f0; border-top-color: #10a37f; border-radius: 50%; animation: spin .7s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }

.je-modal-backdrop { position: absolute; inset: 0; background: rgba(0,0,0,.35); display: flex; align-items: center; justify-content: center; z-index: 100; }
.je-modal { background: #fff; border-radius: 16px; width: 600px; max-height: 80vh; display: flex; flex-direction: column; box-shadow: 0 8px 32px rgba(0,0,0,.12); overflow: hidden; }
.je-modal-header { display: flex; justify-content: space-between; align-items: center; padding: 16px 20px; border-bottom: 1px solid #eef2f6; font-weight: 600; color: #1e293b; }
.je-modal-close { background: transparent; border: none; cursor: pointer; color: #94a3b8; display: flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 6px; transition: all .15s; }
.je-modal-close:hover { background: #f1f5f9; color: #1e293b; }
.je-modal-body { flex: 1; overflow: auto; padding: 16px 20px; font-family: 'Cascadia Code','Fira Code','Consolas',monospace; font-size: .85rem; color: #10a37f; background: #f8fafc; margin: 0; white-space: pre-wrap; word-break: break-all; }
.je-modal-footer { padding: 12px 20px; border-top: 1px solid #eef2f6; display: flex; gap: 8px; }

.je-toast { position: absolute; bottom: 28px; left: 50%; transform: translateX(-50%); background: #1e293b; color: #fff; border-radius: 20px; padding: 8px 20px; font-size: .875rem; box-shadow: 0 4px 12px rgba(0,0,0,.15); z-index: 200; pointer-events: none; white-space: nowrap; }
.toast-fade-enter-active { transition: opacity .2s, transform .2s; }
.toast-fade-leave-active  { transition: opacity .3s, transform .3s; }
.toast-fade-enter-from, .toast-fade-leave-to { opacity: 0; transform: translateX(-50%) translateY(8px); }
/* ── 删除按钮 ── */
.conv-actions { text-align: center; width: 100px; }
.conv-delete-btn {
  display: inline-flex; align-items: center; gap: 4px;
  background: transparent; border: 1px solid #fca5a5;
  color: #ef4444; border-radius: 20px; padding: 4px 12px;
  font-size: .8rem; font-weight: 400; cursor: pointer;
  transition: all .15s;
  width: 75px;   /* ← 改这里控制宽 */
  height: 33px;  /* ← 改这里控制高 */
}
.conv-delete-btn:hover { background: #fef2f2; border-color: #ef4444; }

/* ── 确认弹窗 ── */
.je-modal-sm { width: 420px !important; }
.delete-confirm-body { background: #fff !important; display: flex; flex-direction: column; gap: 10px; }
.delete-confirm-body p { font-size: .95rem; color: #1e293b; line-height: 1.6; }
.delete-confirm-body strong { color: #ef4444; }
.delete-warn { font-size: .82rem !important; color: #94a3b8 !important; }

/* ── 危险按钮 ── */
.je-btn-danger       { background: #ef4444; color: #fff; border: none; }
.je-btn-danger:hover { background: #dc2626; }

</style>