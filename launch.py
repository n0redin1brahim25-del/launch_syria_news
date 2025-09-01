import webbrowser
import time
import sys 
all_urls = [
    "https://x.com/syrianmoi ",   #Official government sources 
    "https://x.com/syrianmofaex",
    "https://x.com/SyMOIGov",
    "https://x.com/SyrMOfE",
    "https://x.com/Sana__gov",
    "https://x.com/SyPresidency",
    "https://x.com/SyriaCivilDef",
    "https://x.com/AlekhbariahSY",
    "https://www.enabbaladi.net/ ", #Syrian mainstream media 
    "https://www.zamanalwsl.net/ ",
    "https://x.com/syr_television",
    "https://english.enabbaladi.net/ ",
    "https://syriadirect.org/",
    "https://x.com/Alhadath_Brk",  #Arab mainstream media
    "https://x.com/AJABreaking", 
    "https://x.com/AJSyriaNow ",
    "https://www.aljazeera.net/",
    "https://www.alarabiya.net/",
    "https://www.alhadath.net/",
    "https://syria.news/",
    "https://x.com/omar_alharir",  #Pro government sources
    "https://x.com/Alaa_Alhaji5 ",
    "https://x.com/ward_337 ",
    "https://x.com/QalaatAlMudiq",
    "https://x.com/NavvarSaban",
    "https://x.com/DeirEzzore ",
    "https://x.com/Levant_24_ ",
    "https://x.com/SdfSpokesperson ",  #Kurdish Sources
    "https://x.com/QSD_Jabha ",
    "https://npasyria.com/",
    "https://hawarnews.com/en/",
    "https://x.com/RudawEnglish ",
    "https://x.com/Roaastudies",   #Idlib/Islamist dissidents 
    "https://x.com/asseraaalsham", 
    "https://www.bbc.com/news/topics/cx1m7zg0w5zt", #International media
    "https://www.theguardian.com/world/syria",
    "https://edition.cnn.com/world/middleeast/syria",
    "https://apnews.com/hub/syria",
    "https://x.com/azelin",        #Western accounts,tolerant of the new government 
    "https://x.com/Charles_Lister",
    "https://syria.liveuamap.com/", #Osint Sources
    "https://x.com/VeSyriaE ",
    "https://www.jpost.com/",        #Zionist Sources
    "https://timesofisrael.com/",
    "https://www.ynet.co.il/home/0,7340,L-8,00.html",
    "https://www.maariv.co.il/",
    "https://news.sky.com/topic/syria-5678/1",    #Turkish media
    "https://www.turkiyetoday.com/",
    "https://www.hurriyet.com.tr/",
    "https://www.dailysabah.com/",
    "https://www.yenisafak.com/en",
    "https://x.com/nawarnajmeh ",   #Interesting people for opinions
    "https://x.com/Aameral_Ali ",
    "https://x.com/dkhalifa",
    "https://x.com/farhad_shami ",
    "https://x.com/nes_comm ",
    "https://x.com/MaissaAlkabbani ",
    "https://x.com/SafwatRaslan ",
    "https://x.com/ReemRifai_ ",]
important_urls = [
    "https://x.com/omar_alharir",
    "https://x.com/Roaastudies",
    "https://x.com/DeirEzzore ",
    "https://x.com/AlekhbariahSY",
    "https://x.com/Alhadath_Brk",
    "https://x.com/AJABreaking",
    "https://syria.liveuamap.com/",
    "https://x.com/syr_television",
    "https://www.enabbaladi.net/ ",
    "https://www.zamanalwsl.net/ ",
    "https://x.com/Alaa_Alhaji5 ",
    "https://x.com/ward_337 ",
    "https://x.com/Sana__gov",
    "https://x.com/QalaatAlMudiq",
    "https://x.com/azelin"
]
def open_websites(urls_to_open):
    """Opens a list of URLs in new browser tabs."""
    print(f"\nOpening {len(urls_to_open)} websites...")
    for url in urls_to_open:
        webbrowser.open_new_tab(url.strip()) # .strip() to remove any leading/trailing whitespace
        time.sleep(1)
    print("All selected websites opened.")
if __name__ == "__main__":
    while True:
        print("\n--- Choose an Option ---")
        print("1. Open Important Sources (Quick Look)")
        print("2. Open All Sources (Thorough Look)")
        print("3. Exit Script")
        choice = input("Enter your choice (1, 2, or 3): ")
        if choice == '1':
            open_websites(important_urls)
            break # Exit the loop after opening sites
        elif choice == '2':
            open_websites(all_urls)
            break # Exit the loop after opening sites
        elif choice == '3':
            print("Exiting the script. Goodbye!")
            sys.exit() # Exit the script cleanly
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
    print("\nScript finished. You can close this window now.")
