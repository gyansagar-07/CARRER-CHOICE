/* CareerChoice local workspace features.
   Data is stored only in this browser until account sync is implemented. */
(() => {
  "use strict";
  const KEY = "careerchoice.workspace.v1";
  const $ = (selector, root=document) => root.querySelector(selector);
  const safeRead = () => {
    try { return JSON.parse(localStorage.getItem(KEY)) || { tracked: [], saved: [] }; }
    catch { return { tracked: [], saved: [] }; }
  };
  let state = safeRead();
  if (!Array.isArray(state.tracked)) state.tracked = [];
  if (!Array.isArray(state.saved)) state.saved = [];
  const persist = () => localStorage.setItem(KEY, JSON.stringify(state));
  const escapeHTML = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const statusOptions = ["Interested","Preparing","Pending review","Applied","Interview","Rejected","Offer","Withdrawn"];
  const statusClass = status => status === "Pending review" ? "pending" : status === "Preparing" ? "review" : "";
  const showToast = message => {
    const toast = $("#toast");
    if (!toast) return;
    toast.textContent = message; toast.classList.add("show");
    clearTimeout(window.ccToastTimer);
    window.ccToastTimer = setTimeout(() => toast.classList.remove("show"), 2800);
  };
  const panel = document.createElement("div");
  panel.className = "card cc-card";
  panel.innerHTML = '<div class="section-head"><h2>Track an opportunity you found</h2><span class="tag">YOUR DATA</span></div><p class="muted">Add a role from a company career page or another source. It stays on this device; no application is submitted.</p><form id="ccAddForm" class="cc-form"><label>Job title<input name="role" required maxlength="120" placeholder="e.g. Graduate Software Engineer"></label><label>Company<input name="company" required maxlength="120" placeholder="e.g. Acme Technologies"></label><label>Job link<input name="url" type="url" maxlength="1000" placeholder="https://careers.company.com/job/123"></label><label>Opportunity type<select name="type"><option>Fresher</option><option>Internship</option><option>Graduate trainee</option><option>Entry-level</option><option>Experienced</option><option>Career switcher</option></select></label><button class="primary" type="submit">＋ Add to my tracker</button></form><div class="cc-note">Your saved roles, tracked opportunities and status updates are stored in this browser only. Avoid using a shared device for private career information.</div>';
  const discover = $("#page-discover");
  if (discover) discover.append(panel);
  const myPanel = document.createElement("div");
  myPanel.className = "card cc-card";
  myPanel.innerHTML = '<div class="section-head"><h2>Your tracked opportunities</h2><button class="action" id="ccExport">Export my data</button></div><div id="ccTrackedList"></div>';
  const appsPage = $("#page-applications");
  if (appsPage) appsPage.append(myPanel);
  const savedPanel = document.createElement("div");
  savedPanel.className = "card cc-card";
  savedPanel.innerHTML = '<div class="section-head"><h2>Saved sample roles</h2><span class="tag">LOCAL SHORTLIST</span></div><div id="ccSavedList" class="cc-saved-list"></div>';
  if (discover) discover.append(savedPanel);
  function renderTracked() {
    const host = $("#ccTrackedList");
    if (!host) return;
    if (!state.tracked.length) {
      host.innerHTML = '<p class="muted">No personal opportunities yet. Add a role from the Discover page to start tracking it.</p>';
      return;
    }
    host.innerHTML = '<div class="cc-table-wrap"><table class="table"><thead><tr><th>Role</th><th>Type</th><th>Status</th><th>Source</th><th></th></tr></thead><tbody>' +
      state.tracked.map(item => '<tr><td><b>'+escapeHTML(item.role)+'</b><br><span class="muted">'+escapeHTML(item.company)+'</span></td><td>'+escapeHTML(item.type)+'</td><td><select class="cc-status" data-status="'+escapeHTML(item.id)+'">'+statusOptions.map(s=>'<option '+(s===item.status?'selected':'')+'>'+s+'</option>').join("")+'</select></td><td>'+(item.url?'<a href="'+escapeHTML(item.url)+'" target="_blank" rel="noopener noreferrer">Open job ↗</a>':'<span class="muted">Not added</span>')+'</td><td><button class="action" data-delete="'+escapeHTML(item.id)+'">Remove</button></td></tr>').join("") +
      '</tbody></table></div>';
  }
  function renderSaved() {
    const host = $("#ccSavedList");
    if (!host) return;
    if (!state.saved.length) { host.innerHTML = '<p class="muted">No sample roles saved. Use “Save role” beside a sample listing.</p>'; return; }
    host.innerHTML = state.saved.map(item => '<div class="cc-saved-row"><div><b>'+escapeHTML(item.role)+'</b><small>'+escapeHTML(item.company)+' · SAMPLE LISTING</small></div><button class="action" data-unsave="'+escapeHTML(item.id)+'">Remove</button></div>').join("");
  }
  $("#ccAddForm")?.addEventListener("submit", event => {
    event.preventDefault();
    const form = event.currentTarget;
    const data = new FormData(form);
    const url = String(data.get("url") || "").trim();
    if (url) {
      try { const parsed = new URL(url); if (!["http:","https:"].includes(parsed.protocol)) throw new Error(); }
      catch { showToast("Enter a valid http or https job link."); return; }
    }
    state.tracked.unshift({
      id: (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random()),
      role: String(data.get("role")).trim(),
      company: String(data.get("company")).trim(),
      url,
      type: String(data.get("type")),
      status: "Interested",
      createdAt: new Date().toISOString()
    });
    persist(); form.reset(); renderTracked(); showToast("Opportunity added to your local tracker.");
  });
  document.addEventListener("click", event => {
    const save = event.target.closest("[data-save]");
    if (save) {
      const id = String(save.dataset.save);
      const source = (window.jobs || []).find(job => String(job.id) === id);
      if (source && !state.saved.some(item => item.id === id)) {
        state.saved.push({id, role: source.role, company: source.company});
        persist(); renderSaved(); showToast("Added to your local shortlist.");
      } else if (source) showToast("That role is already in your shortlist.");
    }
    const remove = event.target.closest("[data-delete]");
    if (remove) { state.tracked = state.tracked.filter(item => item.id !== remove.dataset.delete); persist(); renderTracked(); }
    const unsave = event.target.closest("[data-unsave]");
    if (unsave) { state.saved = state.saved.filter(item => item.id !== unsave.dataset.unsave); persist(); renderSaved(); }
  });
  document.addEventListener("change", event => {
    const select = event.target.closest("[data-status]");
    if (!select) return;
    const item = state.tracked.find(entry => entry.id === select.dataset.status);
    if (item) { item.status = select.value; item.updatedAt = new Date().toISOString(); persist(); showToast("Your opportunity status was updated."); }
  });
  $("#ccExport")?.addEventListener("click", () => {
    const blob = new Blob([JSON.stringify({exportedAt:new Date().toISOString(), ...state}, null, 2)], {type:"application/json"});
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a"); a.href = url; a.download = "careerchoice-my-data.json"; a.click();
    URL.revokeObjectURL(url); showToast("Your local tracker data was exported.");
  });
  renderTracked(); renderSaved();
})();