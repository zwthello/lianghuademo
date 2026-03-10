/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { Download, Terminal, Code2, Server } from 'lucide-react';

export default function App() {
  return (
    <div className="min-h-screen bg-zinc-50 flex items-center justify-center p-6 font-sans text-zinc-900">
      <div className="max-w-3xl w-full bg-white rounded-2xl shadow-xl overflow-hidden border border-zinc-200">
        <div className="bg-zinc-900 p-8 text-white">
          <div className="flex items-center gap-3 mb-4">
            <Code2 className="w-8 h-8 text-emerald-400" />
            <h1 className="text-2xl font-bold">量化交易系统已生成</h1>
          </div>
          <p className="text-zinc-400 text-lg">
            您的前后端分离量化交易系统已成功构建。由于系统包含 Python 后端，请下载源码在本地运行。
          </p>
        </div>

        <div className="p-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
            <div className="bg-zinc-50 p-6 rounded-xl border border-zinc-100">
              <div className="flex items-center gap-2 mb-3 text-indigo-600 font-semibold">
                <Server className="w-5 h-5" />
                <h3>后端 (Python)</h3>
              </div>
              <ul className="text-sm text-zinc-600 space-y-2">
                <li>• FastAPI 异步框架</li>
                <li>• CCXT 交易所接口</li>
                <li>• Pandas-TA 策略计算</li>
                <li>• 凯利公式与ATR风控</li>
              </ul>
            </div>
            
            <div className="bg-zinc-50 p-6 rounded-xl border border-zinc-100">
              <div className="flex items-center gap-2 mb-3 text-emerald-600 font-semibold">
                <Terminal className="w-5 h-5" />
                <h3>前端 (Vue 3)</h3>
              </div>
              <ul className="text-sm text-zinc-600 space-y-2">
                <li>• Vue 3 + Vite</li>
                <li>• Element Plus UI</li>
                <li>• 纯 JavaScript 实现</li>
                <li>• 实时日志与状态监控</li>
              </ul>
            </div>
          </div>

          <div className="bg-indigo-50 rounded-xl p-6 border border-indigo-100">
            <h3 className="font-semibold text-indigo-900 mb-4 flex items-center gap-2">
              <Download className="w-5 h-5" />
              如何获取并运行代码？
            </h3>
            <ol className="list-decimal list-inside space-y-3 text-indigo-800 text-sm">
              <li>点击页面右上角的 <strong>"Export" (导出)</strong> 按钮。</li>
              <li>选择 <strong>"Download ZIP"</strong> 将项目下载到本地。</li>
              <li>解压后，打开根目录下的 <code className="bg-white px-2 py-1 rounded border border-indigo-200">README.md</code> 文件。</li>
              <li>按照 README 中的教程，分别启动 Python 后端和 Node.js 前端。</li>
            </ol>
          </div>
        </div>
      </div>
    </div>
  );
}
