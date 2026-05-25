import json

# ── Classe User — équivalent de tes getters/setters C# ───────────────────────
class User:
    def __init__(self):
        self.text             = None
        self.mot_de_passe     = None
        self.index            = None
        self.ville            = None
        self.checked_checkbox = None
        self.default_checkbox = None
        self.checked_radio    = None
        self.default_radio    = None

    # équivalent toString() en C#
    def __repr__(self):
        return f"User(text={self.text}, ville={self.ville})"


# ── Classe UserReader — équivalent de ta classe de désérialisation C# ─────────
class UserReader:
    def __init__(self, json_file):
        self.json_file = json_file

    def get_users(self):
        with open(self.json_file, "r", encoding="utf8") as f:
            data = json.load(f)

        users = []
        for item in data:
            user                  = User()
            user.text             = item["text"]
            user.mot_de_passe     = item["mot de passe"]
            user.index            = item["index"]
            user.ville            = item["ville"]
            user.checked_checkbox = item["Checked checkbox"]
            user.default_checkbox = item["Default checkbox"]
            user.checked_radio    = item["Checked radio"]
            user.default_radio    = item["Default radio"]
            users.append(user)

        return users