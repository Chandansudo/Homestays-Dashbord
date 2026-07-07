"""
seed_data.py
------------
Sample homestay listings spread across popular destinations in India.
Images are pulled from free-to-use Unsplash source links.
"""

SAMPLE_HOMESTAYS = [
    {
        "name": "Riverside Bamboo Cottage",
        "state": "Kerala",
        "location": "Alleppey, Kerala",
        "price": 2500,
        "description": "A cozy bamboo cottage right on the backwaters with private houseboat access, traditional Kerala breakfast and lush coconut groves around.",
        "image_url": "https://images.unsplash.com/photo-1602391833977-358a52198938?w=800",
        "amenities": "Wi-Fi, AC, Backwater View, Breakfast Included, Kayaking"
    },
    {
        "name": "Misty Hills Homestay",
        "state": "Himachal Pradesh",
        "location": "Manali, Himachal Pradesh",
        "price": 1800,
        "description": "Wooden cottage nestled in apple orchards with snow-capped mountain views, bonfire evenings and home-cooked Himachali food.",
        "image_url": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=800",
        "amenities": "Bonfire, Mountain View, Home Cooked Meals, Parking"
    },
    {
        "name": "Golden Sands Beach House",
        "state": "Goa",
        "location": "Anjuna, Goa",
        "price": 3200,
        "description": "A vibrant beach house 2 minutes from the shore, perfect for sunset views, with an open terrace and hammocks.",
        "image_url": "https://images.unsplash.com/photo-1602343168117-bb8ffe3e2e9f?w=800",
        "amenities": "Beach Access, Wi-Fi, AC, Terrace, Pet Friendly"
    },
    {
        "name": "Royal Haveli Stay",
        "state": "Rajasthan",
        "location": "Udaipur, Rajasthan",
        "price": 4000,
        "description": "Experience royal Rajasthani hospitality in this heritage haveli overlooking Lake Pichola, with hand-painted walls and rooftop dining.",
        "image_url": "https://images.unsplash.com/photo-1524230507669-5ff97982bb5e?w=800",
        "amenities": "Lake View, Rooftop Restaurant, Wi-Fi, AC, Heritage Property"
    },
    {
        "name": "Ganga View Yoga Retreat",
        "state": "Uttarakhand",
        "location": "Rishikesh, Uttarakhand",
        "price": 1500,
        "description": "Peaceful riverside stay with daily yoga sessions, organic meals and stunning views of the Ganga flowing by.",
        "image_url": "https://images.unsplash.com/photo-1544735716-392fe2489ffa?w=800",
        "amenities": "Yoga Sessions, River View, Organic Food, Meditation Hall"
    },
    {
        "name": "Coffee Estate Bungalow",
        "state": "Karnataka",
        "location": "Coorg, Karnataka",
        "price": 2800,
        "description": "Colonial-style bungalow inside a working coffee estate, surrounded by misty hills, spice gardens and waterfalls nearby.",
        "image_url": "https://images.unsplash.com/photo-1587061949409-02df41d5e562?w=800",
        "amenities": "Estate Tour, Bonfire, Wi-Fi, Breakfast Included"
    },
    {
        "name": "Tea Garden Cottage",
        "state": "West Bengal",
        "location": "Darjeeling, West Bengal",
        "price": 2200,
        "description": "Charming cottage surrounded by tea gardens with a view of Kanchenjunga on clear mornings, along with fresh Darjeeling tea tasting.",
        "image_url": "https://images.unsplash.com/photo-1544644181-1484b3fdfc62?w=800",
        "amenities": "Mountain View, Tea Tasting, Bonfire, Parking"
    },
    {
        "name": "White Sand Villa",
        "state": "Andaman and Nicobar Islands",
        "location": "Havelock Island, Andaman",
        "price": 5000,
        "description": "Beachfront villa with private access to turquoise waters, perfect for snorkeling, scuba diving and relaxing beach walks.",
        "image_url": "https://images.unsplash.com/photo-1573843981267-be1999ff37cd?w=800",
        "amenities": "Private Beach, AC, Wi-Fi, Snorkeling, Breakfast Included"
    },
    {
        "name": "Blue Mountain Homestead",
        "state": "Ladakh",
        "location": "Leh, Ladakh",
        "price": 2600,
        "description": "Traditional Ladakhi mud house with panoramic views of the Himalayas, warm hospitality and home-cooked local cuisine.",
        "image_url": "https://images.unsplash.com/photo-1589308078059-be1415eab4c3?w=800",
        "amenities": "Mountain View, Home Cooked Meals, Bonfire, Local Tours"
    },
    {
        "name": "French Quarter Boutique Stay",
        "state": "Puducherry",
        "location": "White Town, Puducherry",
        "price": 2400,
        "description": "Colonial French-style boutique home in the heart of White Town, walking distance to the promenade and cafes.",
        "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
        "amenities": "Wi-Fi, AC, Cafe Nearby, Bicycle Rental"
    },
    {
        "name": "Hilltop Tea House",
        "state": "Tamil Nadu",
        "location": "Ooty, Tamil Nadu",
        "price": 1900,
        "description": "Quaint hilltop home with a garden full of flowers, cool weather year-round and views of rolling tea plantations.",
        "image_url": "https://images.unsplash.com/photo-1571003123894-1f0594d2b5d9?w=800",
        "amenities": "Garden View, Bonfire, Home Cooked Meals, Parking"
    },
    {
        "name": "Pine Forest Retreat",
        "state": "Himachal Pradesh",
        "location": "Shimla, Himachal Pradesh",
        "price": 2100,
        "description": "A tranquil wooden retreat surrounded by tall pine trees, with a fireplace and views of the Shivalik ranges.",
        "image_url": "https://images.unsplash.com/photo-1518602164578-cd0074062767?w=800",
        "amenities": "Fireplace, Forest View, Wi-Fi, Parking"
    },
    {
        "name": "Heritage Stone Cottage",
        "state": "Karnataka",
        "location": "Hampi, Karnataka",
        "price": 2300,
        "description": "Stay in a rustic stone-built cottage surrounded by banana plantations and Hampi's iconic boulder landscapes.",
        "image_url": "https://images.unsplash.com/photo-1600121848594-d8644e57abab?w=800",
        "amenities": "Wi-Fi, AC, Garden View, Heritage Tour, Bicycle Rental"
    },
    {
        "name": "Thar Desert Luxury Camp",
        "state": "Rajasthan",
        "location": "Jaisalmer, Rajasthan",
        "price": 3500,
        "description": "Luxury Swiss tents under the stars with camel safaris, traditional folk music, dance performances, and Rajasthani dinner.",
        "image_url": "https://images.unsplash.com/photo-1590001155093-a3c66ab0c3ff?w=800",
        "amenities": "Desert Safari, Bonfire, Folk Dance, Dinner Included"
    },
    {
        "name": "Wild Orchid Villa",
        "state": "Sikkim",
        "location": "Gangtok, Sikkim",
        "price": 2000,
        "description": "A charming Sikkimese family homestay decorated with orchids, offering local organic food and views of the valley.",
        "image_url": "https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9?w=800",
        "amenities": "Mountain View, Home Cooked Meals, Wi-Fi, Terrace"
    },
    {
        "name": "Wayanad Bamboo Treehouse",
        "state": "Kerala",
        "location": "Wayanad, Kerala",
        "price": 4500,
        "description": "Experience living in a treehouse built of local bamboo, high up in the green rainforest canopy with birdwatching decks.",
        "image_url": "https://images.unsplash.com/photo-1546548970-71785318a17b?w=800",
        "amenities": "Treehouse, Forest View, Wi-Fi, Breakfast Included, Nature Walk"
    },
    {
        "name": "Bohemian Eco-Stay",
        "state": "Tamil Nadu",
        "location": "Auroville, Tamil Nadu",
        "price": 1600,
        "description": "An eco-friendly cottage with open ventilation, terracotta tiling, and organic gardens, located in the peaceful Auroville forest belt.",
        "image_url": "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800",
        "amenities": "Eco Friendly, Wi-Fi, Kitchenette, Garden, Hammock"
    },
    {
        "name": "Ghatside Heritage Haveli",
        "state": "Uttar Pradesh",
        "location": "Varanasi, Uttar Pradesh",
        "price": 2700,
        "description": "A beautifully restored haveli right next to the ghats of River Ganga, featuring sunset terrace views and classical music evenings.",
        "image_url": "https://images.unsplash.com/photo-1561361513-2d000a50f0db?w=800",
        "amenities": "River View, Rooftop Terrace, AC, Wi-Fi, Temple Tour"
    },
    {
        "name": "Dal Lake Royal Houseboat",
        "state": "Jammu and Kashmir",
        "location": "Srinagar, Jammu and Kashmir",
        "price": 4800,
        "description": "A luxurious hand-carved cedar houseboat floating on Dal Lake, offering Shikara rides and authentic Kashmiri Wazwan meals.",
        "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800",
        "amenities": "Lake View, Houseboat, Shikara Ride, Heating, Wi-Fi"
    },
    {
        "name": "Himalayan Stone Retreat",
        "state": "Himachal Pradesh",
        "location": "Kaza, Himachal Pradesh",
        "price": 2200,
        "description": "A rustic stone-and-mud homestay in Spiti Valley, offering traditional wood stove heating and stargazing under pollution-free skies.",
        "image_url": "https://images.unsplash.com/photo-1506318137071-a8e063b4bec0?w=800",
        "amenities": "Mountain View, Heating, Stargazing, Traditional Meals"
    },
    {
        "name": "Kabini Wilderness Lodge",
        "state": "Karnataka",
        "location": "Kabini, Karnataka",
        "price": 3800,
        "description": "A rustic wooden lodge situated on the edge of the wildlife sanctuary, perfect for safari seekers and nature enthusiasts.",
        "image_url": "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=800",
        "amenities": "Jungle View, Safari Bookings, Bonfire, Wi-Fi"
    },
    {
        "name": "Vembanad Lake Heritage Villa",
        "state": "Kerala",
        "location": "Kumarakom, Kerala",
        "price": 3400,
        "description": "A 100-year-old traditional Tharavadu villa overlooking the Vembanad Lake, featuring private fishing decks and Ayurvedic massages.",
        "image_url": "https://images.unsplash.com/photo-1583037189850-1921ae7c6c22?w=800",
        "amenities": "Lake View, Private Deck, Fishing, AC, Breakfast Included"
    },
    {
        "name": "Taj View Heritage Homestay",
        "state": "Uttar Pradesh",
        "location": "Agra, Uttar Pradesh",
        "price": 2900,
        "description": "A modern, welcoming homestay with a stunning rooftop terrace offering clear views of the Taj Mahal monument.",
        "image_url": "https://images.unsplash.com/photo-1564507592333-c60657eea523?w=800",
        "amenities": "Taj View, Rooftop Terrace, Wi-Fi, AC, Breakfast Included"
    },
    {
        "name": "Riverside Alpine Cabin",
        "state": "Himachal Pradesh",
        "location": "Kasol, Himachal Pradesh",
        "price": 1900,
        "description": "A cozy A-frame wooden cabin right next to the roaring Parvati River, surrounded by pine forests and hiking trails.",
        "image_url": "https://images.unsplash.com/photo-1449034446853-66c86144b0ad?w=800",
        "amenities": "River View, Bonfire, Hiking Trails, Pet Friendly"
    },
    # ── NEW HOMESTAYS (sourced from internet research) ──────────────────────
    {
        "name": "Bonsaiyog Garden Homestay",
        "state": "Goa",
        "location": "Vagator, Goa",
        "price": 2300,
        "description": "A serene garden homestay in the heart of North Goa featuring a lush Japanese-style garden, fast Wi-Fi and a caretaker on call. Perfect base for beach hopping around Vagator and Chapora.",
        "image_url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800",
        "amenities": "Wi-Fi, Garden, Parking, AC, Caretaker"
    },
    {
        "name": "Afonso Heritage Guest House",
        "state": "Goa",
        "location": "Panaji, Goa",
        "price": 3300,
        "description": "Stay in the iconic Latin Quarter (Fontainhas) of Panaji, inside a preserved colonial Portuguese home with vibrant azulejo tile work and a rooftop terrace for morning coffee.",
        "image_url": "https://images.unsplash.com/photo-1590523741831-ab7e8b8f9c7f?w=800",
        "amenities": "Heritage Property, Wi-Fi, AC, Terrace, City Tour"
    },
    {
        "name": "Wild Window Forest Retreat",
        "state": "Kerala",
        "location": "Thekkady, Kerala",
        "price": 1600,
        "description": "A cozy forest-view homestay on the edge of Periyar wildlife reserve. Spot elephants from your window, enjoy fresh spice garden tours and handpicked Ayurvedic meals.",
        "image_url": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800",
        "amenities": "Forest View, Wildlife Safari, Spice Tour, Home Cooked Meals, Garden"
    },
    {
        "name": "Marari Beachfront Escape",
        "state": "Kerala",
        "location": "Marari Beach, Kerala",
        "price": 4200,
        "description": "Exclusive beachfront property just steps from the pristine Marari Beach. Wake up to the sound of waves, enjoy fresh seafood, and unwind in the private ocean-facing hammock garden.",
        "image_url": "https://images.unsplash.com/photo-1519046904884-53103b34b206?w=800",
        "amenities": "Private Beach, AC, Wi-Fi, Breakfast, Hammock Garden, Yoga"
    },
    {
        "name": "Kin Vatika Kailash View Homestay",
        "state": "Himachal Pradesh",
        "location": "Kalpa, Himachal Pradesh",
        "price": 2000,
        "description": "Perched above Kalpa village with 360-degree views of the Kailash-Kinnaur ranges, this traditional Himachali home offers organic home-cooked meals and guided apple orchard walks.",
        "image_url": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800",
        "amenities": "360° Mountain View, Organic Meals, Apple Orchard, Wi-Fi, Parking"
    },
    {
        "name": "Latoda Treehouse Hideaway",
        "state": "Himachal Pradesh",
        "location": "Jibhi, Himachal Pradesh",
        "price": 2400,
        "description": "A magical treehouse experience nested in dense deodar cedar trees in the hidden valley of Jibhi. Includes access to an organic garden and a private stream bathing area.",
        "image_url": "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800",
        "amenities": "Treehouse, Forest View, Organic Garden, Stream Access, Bonfire"
    },
    {
        "name": "Raj Mandir Heritage Haveli",
        "state": "Rajasthan",
        "location": "Jodhpur, Rajasthan",
        "price": 2500,
        "description": "A 250-year-old restored haveli just minutes from the mighty Mehrangarh Fort. Enjoy fort-view dining on the rooftop restaurant, surrounded by original Rajput frescoes and blue-city panoramas.",
        "image_url": "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=800",
        "amenities": "Fort View, Rooftop Restaurant, Heritage Property, Wi-Fi, AC"
    },
    {
        "name": "Candy Shop Poolside Apartment",
        "state": "Goa",
        "location": "Candolim, Goa",
        "price": 6100,
        "description": "A stylish 2BHK serviced apartment with a shared swimming pool, modern kitchen and fast Wi-Fi — ideal for families or groups seeking a premium Goa stay close to Candolim Beach.",
        "image_url": "https://images.unsplash.com/photo-1540541338287-41700207dee6?w=800",
        "amenities": "Swimming Pool, Full Kitchen, Wi-Fi, AC, Parking, Beach Nearby"
    },
    {
        "name": "Kongthong Bamboo Village Stay",
        "state": "Meghalaya",
        "location": "Kongthong, Meghalaya",
        "price": 1800,
        "description": "Stay in the famous 'Whistling Village' of Meghalaya where each resident has a unique tune instead of a name. A bamboo cottage immersed in living root bridges and cloud-forest mist.",
        "image_url": "https://images.unsplash.com/photo-1501854140801-50d01698950b?w=800",
        "amenities": "Village Experience, Forest Walk, Local Meals, Cultural Tour"
    },
    {
        "name": "Cherrapunji Cloud Valley Homestay",
        "state": "Meghalaya",
        "location": "Cherrapunji, Meghalaya",
        "price": 2100,
        "description": "Perched on the edge of the world's wettest place, this cliffside homestay offers dramatic valley views, monsoon waterfalls all around, and warm Khasi family hospitality.",
        "image_url": "https://images.unsplash.com/photo-1500534314209-a25ddb2bd429?w=800",
        "amenities": "Valley View, Waterfalls Nearby, Local Meals, Hiking, Wi-Fi"
    },
    {
        "name": "Gangtok Valley View Farmstay",
        "state": "Sikkim",
        "location": "Rumtek, Sikkim",
        "price": 1700,
        "description": "A working organic farm homestay near Rumtek Monastery with breathtaking views of the Sikkim valley, guided bird-watching tours and farm-fresh meals every morning.",
        "image_url": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=800",
        "amenities": "Organic Farm, Valley View, Bird Watching, Monastery Visit, Home Meals"
    },
    {
        "name": "Sunrise Tea Estate Bungalow",
        "state": "West Bengal",
        "location": "Darjeeling, West Bengal",
        "price": 2800,
        "description": "A colonial-era planter's bungalow inside a working Darjeeling tea estate, with a private garden and uninterrupted Kanchenjunga sunrise views from the wrap-around veranda.",
        "image_url": "https://images.unsplash.com/photo-1563911302283-d2bc129e7570?w=800",
        "amenities": "Tea Estate, Kanchenjunga View, Veranda, Tea Tasting, Bonfire"
    },
    {
        "name": "Bastian Heritage Home",
        "state": "Kerala",
        "location": "Fort Kochi, Kerala",
        "price": 900,
        "description": "A traditional Kerala home in Fort Kochi's heritage quarter, offering bicycle rentals, cultural walks past Chinese fishing nets, and authentic toddy-shop cuisine experiences.",
        "image_url": "https://images.unsplash.com/photo-1559825481-12a05cc00344?w=800",
        "amenities": "Wi-Fi, Bicycle Rental, Cultural Tour, Heritage Location"
    },
    {
        "name": "Munnar Misty Valley Eco Lodge",
        "state": "Kerala",
        "location": "Munnar, Kerala",
        "price": 2600,
        "description": "Eco-friendly lodge nestled among rolling tea gardens, offering guided spice garden treks, traditional Kerala cooking classes and yoga sessions overlooking misty Munnar valleys.",
        "image_url": "https://images.unsplash.com/photo-1580674684081-7617fbf3d745?w=800",
        "amenities": "Eco Friendly, Tea Garden View, Cooking Class, Yoga, Spice Tour"
    },
    {
        "name": "Munsiyari Alpine Meadow Homestay",
        "state": "Uttarakhand",
        "location": "Munsiyari, Uttarakhand",
        "price": 2000,
        "description": "A quaint Kumaoni home in the 'Little Kashmir' of Uttarakhand — gateway to the Milam Glacier with majestic Panchachuli peak views and authentic Kumaoni home-cooked cuisine.",
        "image_url": "https://images.unsplash.com/photo-1511884642898-4c92249e20b6?w=800",
        "amenities": "Glacier Treks, Panchachuli View, Home Cooked Meals, Parking, Wi-Fi"
    },
    {
        "name": "Spiti Mud House Homestay",
        "state": "Himachal Pradesh",
        "location": "Langza, Himachal Pradesh",
        "price": 1500,
        "description": "Traditional high-altitude mud-brick home at 4,400 m in Spiti, the land of lamaseries. Fossil hunting in nearby fields, stargazing, and staying with a local Buddhist family.",
        "image_url": "https://images.unsplash.com/photo-1500534314209-a25ddb2bd429?w=800",
        "amenities": "High Altitude, Buddhist Culture, Fossil Hunting, Stargazing, Traditional Meals"
    },
    {
        "name": "Havelock Island Coral Homestay",
        "state": "Andaman and Nicobar Islands",
        "location": "Neil Island, Andaman",
        "price": 3800,
        "description": "Family-run beachside home on Neil Island with direct access to pristine coral beaches. Ideal for snorkeling, scuba diving, and watching phosphorescent waves glow at night.",
        "image_url": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=800",
        "amenities": "Coral Beach, Snorkeling, Scuba Diving, Breakfast, Wi-Fi"
    },
    {
        "name": "Jaipur Pink City Haveli",
        "state": "Rajasthan",
        "location": "Jaipur, Rajasthan",
        "price": 3200,
        "description": "An exquisitely restored pink sandstone haveli in the old walled city, offering guided Pink City heritage walks, camel cart rides through bazaars and rooftop Rajasthani thali dinners.",
        "image_url": "https://images.unsplash.com/photo-1524492412937-b28074a5d7da?w=800",
        "amenities": "Heritage Property, Rooftop Dining, Heritage Walk, AC, Wi-Fi"
    },
    {
        "name": "Ooty Colonial Bungalow",
        "state": "Tamil Nadu",
        "location": "Ooty, Tamil Nadu",
        "price": 3500,
        "description": "A magnificent British-era colonial bungalow with a sprawling garden, original teak flooring and stone fireplace. Explore the famous Botanical Gardens and Nilgiri toy train nearby.",
        "image_url": "https://images.unsplash.com/photo-1471623432079-b009d30b6729?w=800",
        "amenities": "Colonial Heritage, Garden, Fireplace, Mountain View, Parking"
    },
    {
        "name": "Nainital Lake View Cottage",
        "state": "Uttarakhand",
        "location": "Nainital, Uttarakhand",
        "price": 2700,
        "description": "A charming Victorian-era cottage with a private balcony overlooking the emerald Naini Lake. Enjoy boating, cable car rides up Snow View Point and local Kumaoni cuisine from the hosts.",
        "image_url": "https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=800",
        "amenities": "Lake View, Boating, Balcony, Wi-Fi, Home Cooked Meals"
    },

    # ── BUDGET / LOW-COST HOMESTAYS (₹400 – ₹900 per night) ─────────────────
    {
        "name": "Backpacker's Village Room",
        "state": "Himachal Pradesh",
        "location": "Kasol, Himachal Pradesh",
        "price": 450,
        "description": "A no-frills budget room in a local family home, steps away from the Parvati River. Share a warm kitchen, meet other travellers and explore the Kheerganga trekking route from your doorstep.",
        "image_url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800",
        "amenities": "Wi-Fi, Shared Kitchen, River Nearby, Trek Access"
    },
    {
        "name": "Pushkar Desert Budget Stay",
        "state": "Rajasthan",
        "location": "Pushkar, Rajasthan",
        "price": 550,
        "description": "A simple rooftop room in a family home near Pushkar Lake and the famous Brahma Temple. Enjoy free chai every morning and a front-row seat to colourful bazaars and camel fairs.",
        "image_url": "https://images.unsplash.com/photo-1524230507669-5ff97982bb5e?w=800",
        "amenities": "Rooftop, Free Chai, Wi-Fi, Lake Nearby"
    },
    {
        "name": "Hampi Boulder Budget Nest",
        "state": "Karnataka",
        "location": "Hampi, Karnataka",
        "price": 600,
        "description": "A quirky budget room nestled between Hampi's iconic boulders, run by a friendly local family. Wake up to UNESCO heritage monument views and enjoy simple home-cooked South Indian meals.",
        "image_url": "https://images.unsplash.com/photo-1587474260584-136574528ed5?w=800",
        "amenities": "Heritage View, Home Cooked Meals, Bicycle Rental, Wi-Fi"
    },
    {
        "name": "Varanasi Ghat Budget Room",
        "state": "Uttar Pradesh",
        "location": "Varanasi, Uttar Pradesh",
        "price": 700,
        "description": "An affordable room in a century-old townhouse, just a 2-minute walk to Assi Ghat. Perfect for witnessing the sunrise Ganga Aarti and the spiritual rhythm of daily life on the ghats.",
        "image_url": "https://images.unsplash.com/photo-1561361513-2d000a50f0db?w=800",
        "amenities": "Ghat Nearby, Terrace, Aarti View, Wi-Fi"
    },
    {
        "name": "Rishikesh Riverbank Dorm",
        "state": "Uttarakhand",
        "location": "Rishikesh, Uttarakhand",
        "price": 500,
        "description": "Budget private room in a yoga-loving family home perched right above the Ganga. Free morning yoga on the rooftop, close to Laxman Jhula bridge and adventure-sports booking centres.",
        "image_url": "https://images.unsplash.com/photo-1544735716-392fe2489ffa?w=800",
        "amenities": "River View, Free Yoga, Wi-Fi, Adventure Sports Nearby"
    },
    {
        "name": "Old Manali Family Guesthouse",
        "state": "Himachal Pradesh",
        "location": "Old Manali, Himachal Pradesh",
        "price": 650,
        "description": "Cosy low-cost room in a timber-and-stone house in charming Old Manali village. The host family serves homemade apple jam for breakfast and can arrange local treks and paragliding.",
        "image_url": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=800",
        "amenities": "Mountain View, Breakfast, Wi-Fi, Trek Arrangements"
    },
    {
        "name": "Coorg Plantation Budget Cottage",
        "state": "Karnataka",
        "location": "Madikeri, Coorg",
        "price": 800,
        "description": "A budget-friendly room inside a small family-run coffee and pepper plantation. Walk through the estate, pluck fresh coffee cherries and enjoy a hearty Coorgi breakfast — all at pocket-friendly prices.",
        "image_url": "https://images.unsplash.com/photo-1587061949409-02df41d5e562?w=800",
        "amenities": "Estate Tour, Breakfast, Bonfire, Wi-Fi, Parking"
    },
    {
        "name": "Pondicherry French Quarter Budget Room",
        "state": "Puducherry",
        "location": "White Town, Puducherry",
        "price": 750,
        "description": "A budget room inside a colourful colonial house in Pondicherry's heritage White Town. Walking distance to the promenade beach, French cafes and the Sri Aurobindo Ashram.",
        "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
        "amenities": "Heritage Area, Beach Nearby, Bicycle Rental, Wi-Fi"
    },
    {
        "name": "Darjeeling Tea Worker Homestay",
        "state": "West Bengal",
        "location": "Darjeeling, West Bengal",
        "price": 600,
        "description": "Live like a local in a simple tea-worker family home on the hillside with stunning views of Kanchenjunga. Enjoy authentic Nepali-Tibetan home food and a warm community atmosphere.",
        "image_url": "https://images.unsplash.com/photo-1544644181-1484b3fdfc62?w=800",
        "amenities": "Mountain View, Local Meals, Cultural Experience, Bonfire"
    },
    {
        "name": "Puri Beach Budget Homestay",
        "state": "Odisha",
        "location": "Puri, Odisha",
        "price": 500,
        "description": "A clean, affordable family room just 5 minutes from the famous Puri sea beach and the Jagannath Temple. The hosts serve fresh Odia home food and can guide you to sand-art festivals.",
        "image_url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800",
        "amenities": "Beach Nearby, Temple Visit, Home Cooked Meals, Wi-Fi"
    },
    {
        "name": "McLeod Ganj Tibetan Home",
        "state": "Himachal Pradesh",
        "location": "McLeod Ganj, Himachal Pradesh",
        "price": 550,
        "description": "A humble Tibetan-style room with a resident Buddhist family near the Dalai Lama Temple. Share momos and butter tea with your hosts and join free meditation sessions nearby.",
        "image_url": "https://images.unsplash.com/photo-1539367628448-4bc5c9d171c8?w=800",
        "amenities": "Tibetan Culture, Meditation Access, Free Breakfast, Wi-Fi"
    },
    {
        "name": "Alleppey Backwater Budget Stay",
        "state": "Kerala",
        "location": "Alleppey, Kerala",
        "price": 650,
        "description": "A budget room in a canalside village home with free access to a small rowboat on the backwaters. The family serves a traditional Kerala Sadhya meal on banana leaf upon request.",
        "image_url": "https://images.unsplash.com/photo-1602391833977-358a52198938?w=800",
        "amenities": "Backwater View, Rowboat, Kerala Sadhya, Wi-Fi, Cycling"
    }
]
