import streamlit as st
st.title("🎮 Моята колекция от игри")
st.header("🎮 Моите любими игри")

games = ["Minecraft" , "League Of Legends" , "Fortnite", "Valorant" , "Resident Evil" , "SIMS4" , "Five NIght's At Freddy's", "Roblox"]
genres = ["Adventures" , "Strategy" , "Action" , "Action" , "Horror" , "Simulation" , "Horror" , "Everything"]
images = ["https://store-images.s-microsoft.com/image/apps.17382.13510798885735219.9735d495-578c-4a4c-b892-3eb3a780b3a0.d3792486-cf98-40c0-a2c1-d6443f0e2b70?q=90&w=177&h=265", 
          "https://store-images.s-microsoft.com/image/apps.18996.14127010465288187.f9de4a96-0ee4-4da3-bf66-d4132b38c599.caf661a7-e0b3-492d-b91b-63627e47283e?q=90&w=177&h=265",
          "https://cdn1.epicgames.com/spt-assets/prod-fn/image-1i7db.png?resize=1&w=1280&h=720&quality=medium",
          "https://files.kick.com/images/subcategories/64/banner/responsives/cocqbp___banner_258_258.webp",
          "https://www.residentevil.com/switch2/assets/images/index/mv/re4_re.jpg",
         "https://m.media-amazon.com/images/I/51TucFenMAL._SY445_SX342_QL70_FMwebp_.jpg",
         "https://store-images.s-microsoft.com/image/apps.31634.14220428816844078.75ad8874-64ac-4c0b-b31f-92eb1bbb86b3.82603e34-f662-4174-836f-971e8b61e450?q=90&w=177&h=265",
         "https://i0.wp.com/mnn.mv/wp-content/uploads/2025/09/roblox.webp?w=1920&ssl=1"]
for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.image(images[i], width=250)
    st.divider()


col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.header("🎮 Моите любими игри")



