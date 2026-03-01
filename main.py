from Booking.booking import Booking
ages = [15,16]
with Booking(False) as bot:
    bot.land_first_page()
    bot.change_currency('FJD')
    bot.place_to_go('new york')
    bot.check_in_out(checkIndate="2026-03-04", checkOndate="2026-03-06")
    bot.number_of_adults(4,*ages)
    bot.search()
    bot.apply_filterations(5)
    bot.report_results()
