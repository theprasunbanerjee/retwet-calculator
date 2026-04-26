# RetWet - Market Shopping Calculator

A simple calculator for quick price/weight/rate calculations while shopping at local markets.

## 💡 Why This Exists

Standing in a crowded fish market, vendor says "₹480 per kg" and you want ₹250 worth. Can you calculate the grams quickly while people are pushing behind you?

Or vendor hands you a packet for ₹340, claims it's correct for ₹850/kg rate. How do you verify without fumbling with calculator app doing mental math?

RetWet does the math instantly. Simple.

## 🔧 What It Does

- **Price Calculator**: Rate/kg + Weight (grams) → Total Price
- **Weight Calculator**: Rate/kg + Total Price → Weight (grams)  
- **Rate Calculator**: Weight (grams) + Total Price → Rate/kg

That's it. Minimal UI, instant results.

## 📦 Installation & Running

```bash
git clone https://github.com/yourusername/retwet.git
cd retwet
pip install streamlit
streamlit run app.py
```

Opens at `http://localhost:8501`

## 🎯 Example Usage

**Buying Fish:**
- Vendor: "₹850/kg"
- You want: ₹340 worth
- RetWet → Select Weight → Enter 850, 340 → **400 grams**

**Verifying Vendor:**
- Given: 650 grams
- Charged: ₹520  
- RetWet → Select Rate → Enter 650, 520 → **₹800/kg** (now you know)

**Quick Price Check:**
- Rate: ₹480/kg
- Scale shows: 750g
- RetWet → Select Price → Enter 480, 750 → **₹360**

## 🛠️ Tech Stack

- Python 3.x
- Streamlit

## 📝 Current Status

**Version 1.0** - Web-based calculator (requires internet/local server)

⚠️ **Note**: Currently runs as a web app. Needs internet connection or local server running.

## 🔮 Planned Improvements

- **Convert to Android app for true offline usage** (main priority)
- Refactor code using OOP for better structure
- Add Indian change calculator (₹500 note, no change? How to split?)
- Clean up code organization

## 👨‍💻 Author

**Prasun Banerjee**  
Kolkata, India

---

*Built to solve a real problem at Kolkata markets. Currently web-based, Android app coming soon.*
