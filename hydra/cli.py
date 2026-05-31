from .core import (
    email_analysis,
    email_lookup_and_verification,
    geospatial_intelligence,
    google_dorking,
    image_geolocation,
    ip_geolocation_blacklist,
    metadata_extraction,
    phone_number_lookup,
    reverse_image_search,
    social_media_investigation,
    domain_investigation,
    wayback_machine_lookup,
    website_metadata_and_entity_scraper,
    print_logo,
    print_menu,
    input_menu_choice,
    print_blue_heading,
    BLUE,
    WHITE,
    RESET,
    RED,
    GREEN,
    YELLOW,
)


def main() -> None:
    print_logo()
    while True:
        print_menu()
        choice = input_menu_choice()
        try:
            ci = int(choice)
        except ValueError:
            print(f"{RED}Invalid input. Enter a number 1-14.{RESET}")
            continue

        if ci == 1:
            image_geolocation()
        elif ci == 2:
            social_media_investigation()
        elif ci == 3:
            email_analysis()
        elif ci == 4:
            email_lookup_and_verification()
        elif ci == 5:
            domain_investigation()
        elif ci == 6:
            metadata_extraction()
        elif ci == 7:
            google_dorking()
        elif ci == 8:
            wayback_machine_lookup()
        elif ci == 9:
            ip_geolocation_blacklist()
        elif ci == 10:
            website_metadata_and_entity_scraper()
        elif ci == 11:
            phone_number_lookup()
        elif ci == 12:
            reverse_image_search()
        elif ci == 13:
            geospatial_intelligence()
        elif ci == 14:
            print(f"\n{BLUE}Exit selected. Stay ethical and safe!{RESET}\n")
            break
        else:
            print(f"{RED}Choice out of range. Use 1-14.{RESET}")

        print("\n" + "=" * 80 + "\n")
