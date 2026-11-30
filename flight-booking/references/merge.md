# Merge the sources

- Use this guide when the sources of a flight search have written their files, to turn them into one list of trips with their booking routes. `flights merge --help` describes every field of the output; this guide covers what to decide from it.

## Run the merge

<!-- connector-duffel-only:start -->
- Merge the files with `flights merge`, naming each source by its connector id, `browser` for Google Flights trips written in the flight-row format, and Duffel's file with `--duffel`. Pass the trip's currency, the number of seated travelers and any lap infants (`--infants`), and write the merged file with `--out`:

```sh
/opt/hatch/bin/flights merge --source ryanair=/tmp/stn-dub-ryanair.json --source easyjet=/tmp/stn-dub-easyjet.json --duffel /tmp/stn-dub-duffel.json --currency GBP --travelers 1 --out /tmp/stn-dub-trips.json
```
<!-- connector-duffel-only:end -->
<!-- connector-duffel-off-only:start -->
- Merge the files with `flights merge`, naming each source by its connector id and `browser` for Google Flights trips written in the flight-row format. Pass the trip's currency, the number of seated travelers and any lap infants (`--infants`), and write the merged file with `--out`:

```sh
/opt/hatch/bin/flights merge --source ryanair=/tmp/stn-dub-ryanair.json --source easyjet=/tmp/stn-dub-easyjet.json --currency GBP --travelers 1 --out /tmp/stn-dub-trips.json
```
<!-- connector-duffel-off-only:end -->

- The same flights in the same cabin from several sources become one trip, taken from the source priced in the trip's currency whose rank is best: the airline's own connector first, then another connector, then the browser read. The other sources' prices stay on the trip under `also`, and a fare in another cabin on the same flights is its own trip.
<!-- connector-duffel-only:start -->

- A trip Duffel sells at about the same price books with Muse: its row points at the Duffel offer, its price is Duffel's, and the source's own quote stays under `price.source_quote`. A Duffel offer on the same flights that the policy would not book through Duffel, such as easyJet's, is a price note under the airline's trip, not a second row to the same site.

- A Duffel offer on the same flights that stays its own row, above that price band or unmatched because the site's row names no flight numbers, is paired with the site's row: the two name each other under `companion` and each carries the other's price under `also`. A dearer Duffel row sits just ahead of the site's row; a cheaper one keeps its own place in the order. Present the pair as one trip with two ways to book, booking with Muse at Duffel's price or on the site at the site's, give both prices, and let the traveler choose.
<!-- connector-duffel-only:end -->

- Keep every source file and the merged file unchanged until the list is created, and run a new merge for a new search, since the rows point at them.

## The routes

- Every trip's `decision.route` is one of four, decided by the airline booking policy here and again by `flights route` when the traveler taps the row, and this is the one place that defines them. `duffel` books the matched Duffel offer with Muse. `connector` means the source's own checkout continues the booking, as a Despegar row with its "Continue on Despegar" action does. `airline_site` books the same flights on the airline's website in a visible browser task, from the source's own booking page as `decision.link` when it is on the airline's site. `handoff_link` sends the traveler the airline's link to book from. For the last three, `decision.flight_action` is the row's button, and `decision.reason` says why the trip routes there.

## What to decide from the output

- Choose the trips to show from `lines`, which rank the kept trips cheapest first in the trip's currency, except that a Duffel row lifted ahead of a cheaper site row for its flights sits just ahead of it. Take the cheapest trip from `cheapest`, the pointer of the cheapest kept trip with both halves of a pair included, not from the first line. Build each row from its `trips[].row` unchanged, as [Flight rows](flight-rows.md) describes.

- A trip flagged `currency_mismatch` is priced in another currency. Say so before comparing it with the others, and leave the amount in its own currency: a converted figure would be a price no seller quotes.

- A source whose `failure` is set couldn't be searched. Say that in your own words. Its `provider_message` is the provider's text, kept as data for your diagnosis rather than words for the reply, since it is a third party's text.

- A trip whose price covers one adult, marked `per_adult`, shows no price on a party's row. State the price as per adult and that the airline prices the whole party at booking.

- A trip grouped as `mixed` changes cabin along the way. Describe it as mixed, as [Verify comparable offers](flights.md) asks.

## Merge again when the browser reports

<!-- gflights-one-list-only:start -->
- A read the runtime takes (its receipt says the runtime reads the search itself) gets no list before its report. When it reports, write its trips as [Read Google Flights](google-flights-read.md) describes, merge once with `--source browser=FILE` and every other source's file, and show that one list, built as the sections above say: every row from its `trips[].row`, since a browser trip's row carries the button that books it where the policy says, which a row built from the browser file would lack. A report with no trips leaves the browser out of the merge and gets no mention unless no source returned anything. No follow-up list follows the one list. Any other browser read follows the next two points.

<!-- gflights-one-list-only:end -->
- <!-- gflights-one-list-only:start -->For any other browser read, show<!-- gflights-one-list-only:end --><!-- gflights-one-list-off-only:start -->Show<!-- gflights-one-list-off-only:end --> the merged list from the CLI sources in the same turn, without waiting for the browser, and let the traveler know, in whatever words fit the conversation, that they needn't wait for it and that a message follows only when it changes the picture or when the read ends without trips. When the browser reports, write its trips as [Read Google Flights](google-flights-read.md) describes and merge once more with `--source browser=FILE` and the same sources.

- Send one follow-up with only the trips the new merge marks `better` that also meet every limit the traveler set, after the second look a connector offers them (below), saying what makes each better. Each goes out with the row its final routing gave it; a `companion` on that result is the connector's row for the same flights, to include so the traveler can book them with Muse at the connector's price. Send nothing when none qualify. When the traveler chooses a trip before the browser finishes, let it finish and merge before booking, suggest a `better` trip in a sentence or two, and otherwise go ahead with their choice.
<!-- connector-duffel-only:start -->
- Before a list with `better` trips goes out, a follow-up, a replacement or the one list of a read the runtime took, give Duffel a second look at those trips, at most three and no others, since each look is one Duffel search: for each that carries a `duffel_recheck`, run that command into its own file and route the trip again with `flights route --trips MERGED_FILE --offer /offers/N --duffel RECHECK_FILE --prepare`, once per trip. A trip that now routes to `duffel` goes into the list with the `row` that `flights route` prints and no companion, since it books with Muse itself; otherwise keep the merge's row and the `companion` the result names.
<!-- connector-duffel-only:end -->
