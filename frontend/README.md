# 🚖 Uber Clone Frontend (React + Vite)

This repository contains the frontend for an Uber-like ride-hailing application.  
It provides the user interface for booking rides, tracking captains in real time, and handling user/captain workflows.

---

## 🔧 Tech Stack
- **React (Vite)**
- **React Router**
- **Tailwind CSS**
- **Context API**
- **Socket.io Client**
- **@react-google-maps/api**

---

## 📌 Features
- User & Captain login/register screens  
- Pickup and destination search with Google Autocomplete  
- Interactive map with route drawing and live updates  
- Fare estimation based on Maps API  
- Ride states: request → searching → assigned → tracking → complete  
- Real-time captain movement using Socket.io  
- Responsive UI for mobile and desktop  

---

## 🚀 Project Structure
src/
├── components/ # UI components (maps, popups, panels)
├── context/ # User, Captain, Socket contexts
├── pages/ # Screens for user and captain flows
├── App.jsx # Main app routing
└── main.jsx # Entry point

yaml
Copy code

---

## ▶️ Running the Frontend

### 1. Install dependencies
```bash
npm install
2. Add environment variables
Create a .env file:

env
Copy code
VITE_GOOGLE_MAPS_API_KEY=your_api_key
VITE_BASE_URL=http://localhost:3000   # Backend URL
3. Start the Development Server
bash
Copy code
npm run dev
📝 Notes
Requires the backend to be running for authentication and ride workflows.

Google Maps API key must have Places, Geocoding, and Directions enabled.

No third-party template credits or certificates are included.

📄 License
This project is for learning and development purposes.

yaml
Copy code

---