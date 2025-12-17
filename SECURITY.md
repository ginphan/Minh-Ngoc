# 🔐 Security Best Practices

## Protecting Your API Keys

This project uses environment variables to store sensitive API keys. **Never commit your actual API keys to GitHub.**

### Setup Instructions

1. **Create a `.env` file** (this file is automatically ignored by git):
   ```bash
   cp .env.example .env
   ```

2. **Add your API key** to the `.env` file:
   ```
   GOOGLE_GEMINI_API_KEY=your_actual_api_key_here
   ```

3. **Verify `.gitignore`** includes `.env`:
   - The `.gitignore` file already excludes `.env` files
   - Never remove `.env` from `.gitignore`

4. **Load environment variables** (already handled by the code):
   - On Windows PowerShell: `$Env:GOOGLE_GEMINI_API_KEY = "your_key"`
   - Or use `python-dotenv` to auto-load from `.env` file

### Before Pushing to GitHub

✅ **Checklist:**
- [ ] `.env` file is in `.gitignore`
- [ ] No API keys in any committed code
- [ ] `.env.example` provided (without real keys)
- [ ] Run `git status` to verify `.env` is not staged

### Emergency: If You Accidentally Committed an API Key

1. **Revoke the key immediately** in Google Cloud Console
2. **Generate a new key**
3. **Remove from Git history**:
   ```bash
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   git push origin --force --all
   ```
4. **Use BFG Repo-Cleaner** (easier method):
   ```bash
   bfg --delete-files .env
   git reflog expire --expire=now --all
   git gc --prune=now --aggressive
   ```

### Additional Security

- Consider using **GitHub Secrets** for CI/CD
- Use **environment-specific** config files
- Enable **GitHub secret scanning** in repository settings
