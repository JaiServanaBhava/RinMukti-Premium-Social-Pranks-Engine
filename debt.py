import os
import json
import time
import threading
import webview
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options as ChromeOptions

class RinMuktiAPI:
    def __init__(self):
        # Setup path in user's Local AppData directory on C: Drive
        user_local_appdata = os.path.join(os.environ.get("USERPROFILE"), "AppData", "Local", "RinMukti")
        os.makedirs(user_local_appdata, exist_ok=True)
        
        self.json_path = os.path.join(user_local_appdata, 'debtors.json')
        self.profile_path = os.path.join(user_local_appdata, 'rinmukti_profile')
        self._window = None

    def set_window(self, window):
        self._window = window

    def load_debtors(self):
        """Loads entries from AppData on startup."""
        if not os.path.exists(self.json_path):
            return []
        try:
            with open(self.json_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []

    def save_debtors(self, data):
        """Saves data instantly to AppData folder."""
        try:
            with open(self.json_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return {"status": "success"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def execute_bot(self):
        """Launches the Selenium Automation inside a background thread."""
        threading.Thread(target=self._run_selenium_automation, daemon=True).start()

    def _run_selenium_automation(self):
        debtors = self.load_debtors()
        if not debtors:
            self._window.evaluate_js("alert('❌ Please add at least one target before running the bot!');")
            self._window.evaluate_js("window.dispatchEvent(new CustomEvent('bot-finished'));")
            return

        options = ChromeOptions()
        options.add_experimental_option("detach", True)
        
        # Point profile path safely to AppData folder on C: Drive
        options.add_argument(f"--user-data-dir={self.profile_path}")
        
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        
        # Anti-detection tweaks
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("--disable-blink-features=AutomationControlled")
        
        try:
            driver = webdriver.Chrome(options=options)
            wait_long = WebDriverWait(driver, 60)
            wait_short = WebDriverWait(driver, 15)
            
            for debtor in debtors:
                amount_owed = debtor.get("amount_owed", 0)
                username = debtor.get("username", "Unknown")
                
                if amount_owed > 0:
                    target_url = debtor.get("instagram_url", f"https://www.instagram.com/{username}/")
                    message = debtor.get("message")
                    
                    print(f"Navigating to profile: {target_url}")
                    try:
                        driver.get(target_url)
                        
                        first_post_selector = "a[href*='/p/']"
                        first_post = wait_long.until(EC.presence_of_element_located((By.CSS_SELECTOR, first_post_selector)))
                        
                        driver.execute_script("arguments[0].click();", first_post)
                        time.sleep(4)
                        
                        comment_box_selector = "textarea[aria-label='Add a comment…'], textarea[placeholder='Add a comment…'], textarea[aria-label='Add a comment...']"
                        comment_box = wait_short.until(EC.presence_of_element_located((By.CSS_SELECTOR, comment_box_selector)))
                        
                        driver.execute_script("arguments[0].click();", comment_box)
                        time.sleep(2)
                        
                        comment_box = wait_short.until(EC.presence_of_element_located((By.CSS_SELECTOR, comment_box_selector)))
                        comment_box.send_keys(message)
                        time.sleep(2)
                        
                        post_button_xpath = "//*[text()='Post' and @role='button'] | //button[text()='Post'] | //div[text()='Post']"
                        try:
                            post_button = wait_short.until(EC.element_to_be_clickable((By.XPATH, post_button_xpath)))
                            driver.execute_script("arguments[0].click();", post_button)
                        except Exception:
                            comment_box.send_keys(Keys.ENTER)
                            
                        time.sleep(4)
                        
                    except Exception as e:
                        print(f"Error processing user {username}: {e}")
            
        except Exception as startup_error:
            print(f"Selenium initialization error: {startup_error}")
            self._window.evaluate_js("alert('❌ Automation Error! Check command line.');")
        finally:
            self._window.evaluate_js("window.dispatchEvent(new CustomEvent('bot-finished'));")

# UI Layer: HTML5 + Tailwind CSS + AlpineJS
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <script src="https://cdn.tailwindcss.com"></script>
    <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>
    <style>
        body {
            background: radial-gradient(circle at 50% 50%, #1a1235 0%, #090714 100%);
            min-height: 100vh;
            user-select: none;
        }
        .glass-panel {
            background: rgba(26, 21, 44, 0.45);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.06);
        }
        [x-cloak] { display: none !important; }
    </style>
</head>
<body class="text-slate-100 font-sans antialiased p-6 relative" x-data="debtorApp()" x-init="init()" @bot-finished.window="botActive = false">

    <div x-show="botActive" class="fixed inset-0 bg-slate-950/90 backdrop-blur-md z-50 flex flex-col items-center justify-center space-y-4" x-cloak>
        <span class="text-5xl animate-spin">🔱</span>
        <h2 class="text-2xl font-bold text-amber-400 tracking-wide animate-pulse">Prank Automation Running...</h2>
        <p class="text-xs text-slate-400 max-w-sm text-center">Log into Instagram in the browser window if prompted. Your session data is safely saved to your C: Drive AppData directory.</p>
    </div>

    <div class="max-w-5xl mx-auto space-y-6">
        <header class="flex justify-between items-center border-b border-purple-950/40 pb-4">
            <div class="flex items-center gap-3">
                <span class="text-4xl filter drop-shadow-[0_0_12px_rgba(234,179,8,0.5)]">🔱</span>
                <div>
                    <div class="flex items-center gap-2">
                        <h1 class="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-amber-400 via-orange-400 to-purple-400">
                            RinMukti
                        </h1>
                        <span class="bg-rose-500/10 border border-rose-500/30 text-rose-400 text-[10px] uppercase font-bold tracking-widest px-2 py-0.5 rounded-full flex items-center gap-1">
                            🎭 Prank Mode Active
                        </span>
                    </div>
                    <p class="text-slate-400 text-xs mt-0.5">Automated Social Reminder & Fun Scripting Engine 🚀</p>
                </div>
            </div>
            <button @click="launchPrankEngine()" :disabled="debtors.length === 0" class="bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 text-slate-950 font-extrabold text-xs px-5 py-2.5 rounded-xl transition duration-300 shadow-[0_0_15px_rgba(245,158,11,0.4)] flex items-center gap-1.5 disabled:opacity-30 disabled:pointer-events-none">
                🚀 Execute Prank Bot
            </button>
        </header>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div class="glass-panel p-5 rounded-2xl space-y-4 shadow-2xl h-fit border-amber-500/10">
                <div class="flex items-center justify-between border-b border-slate-800/60 pb-2">
                    <h2 class="text-md font-bold text-amber-400 flex items-center gap-2">🎯 Lockdown Target</h2>
                    <span class="text-lg">💸</span>
                </div>
                
                <form @submit.prevent="addDebtor" class="space-y-3">
                    <div>
                        <label class="block text-[10px] font-semibold uppercase tracking-wider text-slate-400 mb-1">👤 Instagram Username</label>
                        <input type="text" x-model="form.username" required placeholder="friend_username" class="w-full bg-slate-950/60 border border-purple-950/60 rounded-xl px-3 py-2 text-xs focus:outline-none focus:border-amber-500 text-white">
                    </div>
                    <div>
                        <label class="block text-[10px] font-semibold uppercase tracking-wider text-slate-400 mb-1">💰 Fake Debt Amount (₹)</label>
                        <input type="number" x-model.number="form.amount_owed" required placeholder="2500" class="w-full bg-slate-950/60 border border-purple-950/60 rounded-xl px-3 py-2 text-xs focus:outline-none focus:border-amber-500 text-white">
                    </div>
                    <div>
                        <label class="block text-[10px] font-semibold uppercase tracking-wider text-slate-400 mb-1">💬 Custom Prank Text (Optional)</label>
                        <textarea x-model="form.message" rows="2" placeholder="Leave empty for default message..." class="w-full bg-slate-950/60 border border-purple-950/60 rounded-xl px-3 py-2 text-xs focus:outline-none focus:border-amber-500 resize-none text-white"></textarea>
                    </div>
                    <div class="bg-purple-950/20 border border-purple-900/40 p-2.5 rounded-xl space-y-1">
                        <span class="text-[9px] font-bold text-purple-400 uppercase tracking-widest block">👁️ Live Preview</span>
                        <p class="text-[11px] text-slate-300 italic" x-text="getLiveDefaultMessage()"></p>
                    </div>
                    <button type="submit" class="w-full bg-gradient-to-r from-purple-950/60 to-slate-800 hover:from-purple-900/60 hover:to-slate-700 text-amber-300 font-bold py-2.5 rounded-xl border border-amber-500/20 text-xs transition duration-300 flex items-center justify-center gap-1.5 shadow-lg">
                        ⚡ Arm Prank Target
                    </button>
                </form>
            </div>

            <div class="lg:col-span-2 space-y-3">
                <div class="flex justify-between items-center">
                    <h2 class="text-md font-bold text-slate-200 flex items-center gap-1.5">🔥 Current Hitlist (<span x-text="debtors.length"></span>)</h2>
                    <span class="text-xs px-2.5 py-0.5 bg-amber-500/10 border border-amber-500/20 text-amber-400 rounded-full font-mono flex items-center gap-1">
                        Total Fun-Debt: ₹<span x-text="getTotalOwed()"></span> 👑
                    </span>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                    <template x-for="(debtor, index) in debtors" :key="index">
                        <div class="glass-panel p-4 rounded-xl relative group border border-purple-950/30 hover:border-amber-500/30 transition-all duration-200 shadow-md">
                            <div class="flex justify-between items-start">
                                <div>
                                    <h3 class="font-bold text-sm text-slate-100 flex items-center gap-1"><span class="text-purple-400">@</span><span x-text="debtor.username"></span></h3>
                                    <p class="text-[11px] text-amber-400 font-mono mt-0.5">💰 Fun Balance: ₹<span x-text="debtor.amount_owed"></span></p>
                                </div>
                                <button @click="removeDebtor(index)" class="text-slate-500 hover:text-rose-400 p-1 rounded-lg transition">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
                                </button>
                            </div>
                            <p class="mt-2 text-[11px] text-slate-400 bg-slate-950/40 p-2 rounded-lg border border-purple-950/40 line-clamp-2 italic" x-text="debtor.message"></p>
                        </div>
                    </template>
                    <template x-if="debtors.length === 0">
                        <div class="col-span-full border border-dashed border-purple-950/40 p-12 text-center rounded-xl bg-slate-950/20">
                            <p class="text-slate-500 text-xs">🧘 All targets dropped. No active pranks running.</p>
                        </div>
                    </template>
                </div>
            </div>
        </div>
    </div>

    <script>
        function debtorApp() {
            return {
                debtors: [],
                form: { username: '', amount_owed: '', message: '' },
                botActive: false,
                getLiveDefaultMessage() {
                    let dynamicAmount = (this.form.amount_owed && this.form.amount_owed > 0) ? this.form.amount_owed : 2500;
                    return `Bhai photo toh badhiya hai, par mere ₹${dynamicAmount} kab wapas kar raha hai?`;
                },
                init() {
                    if (window.pywebview) { this.loadData(); } else { window.addEventListener('pywebviewready', () => this.loadData()); }
                },
                async loadData() { this.debtors = await pywebview.api.load_debtors(); },
                async syncBackend() { await pywebview.api.save_debtors(JSON.parse(JSON.stringify(this.debtors))); },
                async addDebtor() {
                    let finalMessage = this.form.message.trim() === '' ? this.getLiveDefaultMessage() : this.form.message;
                    this.debtors.push({
                        username: this.form.username,
                        instagram_url: `https://www.instagram.com/${this.form.username}/`,
                        amount_owed: Number(this.form.amount_owed),
                        message: finalMessage
                    });
                    this.form.username = ''; this.form.amount_owed = ''; this.form.message = '';
                    await this.syncBackend();
                },
                async removeDebtor(index) { this.debtors.splice(index, 1); await this.syncBackend(); },
                getTotalOwed() { return this.debtors.reduce((sum, item) => sum + (item.amount_owed || 0), 0); },
                launchPrankEngine() { this.botActive = true; pywebview.api.execute_bot(); }
            }
        }
    </script>
</body>
</html>
"""

if __name__ == '__main__':
    api = RinMuktiAPI()
    window = webview.create_window('RinMukti', html=HTML_CONTENT, js_api=api, width=1010, height=630)
    api.set_window(window)
    webview.start()