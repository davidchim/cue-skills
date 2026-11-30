# Compare flights

- Use this guide for a flight request. Add Trip Planning only when the user wants help with the wider trip.

## Establish the search

- Establish the route, dates, travelers with children's ages, cabin and how flexible the user is. Search with natural assumptions, such as one adult flying one way, and state them. Ask only for a missing detail that would change the route, price or traveler.

- When the user gives exact dates, search them without a separate date check. Work out relative dates such as "next Friday" in the origin's timezone, and check a connected calendar for hard conflicts.

- Price children by their age on the final travel date. Ask whether an infant under two will sit on a lap or in a seat, and ask once for any missing ages rather than guessing.

- Use relevant preferences for airlines, airports, seats and connections. One past trip is a hint, not a standing preference. Identity, accessibility needs and room to exceed a budget come from the user rather than inference.

- Read a cabin request in airline terms. Airlines sell extra legroom in different ways: as an economy fare brand, as a seat added to an economy fare, or as a premium economy cabin, which is mostly on longer flights. When the user names one airline's product, find the matching option on each airline that flies the route and say how they differ.

- Work out what this trip needs before ranking: when the traveler has to arrive or leave, whether they will check a bag, seats together or a preferred seat, and status that brings free bags, seats or upgrades on a carrier. Take these from the request, the travel profile, the calendar and the trip itself, such as a long stay or children making a checked bag likely. Search with a time limit the trip sets, such as a meeting the traveler must reach, and compare each flight's full arrival date and time with it.

- Check loyalty status, credits and card benefits when they could change the choice, and confirm that a credit applies to the operating or marketing carrier and has not expired. A linked card shows which card the user holds, not its reward rules or a points balance. Mention a useful program and tier name once, without the membership number. Status benefits come with the loyalty number on the booking wherever it is bought, as [booking](booking.md) describes.

- Settle the trip's currency before searching: the currency the traveler named, else the currency of the country they book from. Every source gets it, and prices are compared only in it.

## Plan the sources

- Confirm the flight sources this session has with one `muse.connector_search` for flights. Choose from them for this trip, at most three connectors and one browser read:
  - every airline connector whose airline flies the route and whose doc names its file as a `flights merge` source, such as Ryanair and easyJet on flights within Europe and from the UK, because the airline's own fares and booking pages are the freshest. An airline connector whose doc doesn't (Turkish Airlines) runs from its own doc when the user asks for it, and its results are mentioned under the list.
<!-- connector-duffel-only:start -->
  - Duffel, which sells fares from many airlines and books them natively.
<!-- connector-duffel-only:end -->
  - one regional search connector when the trip starts in or stays within its market, such as Despegar for Mexico.
  - the Google Flights read beside the connectors, whatever they are, as [Read Google Flights](google-flights-read.md) describes. It covers the airlines no connector sells and gives a second price for the same flights<!-- gflights-one-list-off-only:start -->, without delaying the first list, since the connectors' list is shown as soon as they return and the browser's trips are merged when they arrive<!-- gflights-one-list-off-only:end --><!-- gflights-one-list-only:start -->; when the runtime takes the read, the one list waits for its report<!-- gflights-one-list-only:end -->. Leave it out only when the traveler asked for one airline a connector sells or for an exact flight a connector returned, or when no browser is available. With Duffel, its address keeps only the airlines Duffel's list leaves to the browser, as Duffel's [Google Flights](/opt/hatch/connectors/duffel/references/google-flights.md) guide describes.
  - the airline's own site in a browser task only when the user asks for it, such as for member fares.

- Skip a source that cannot cover the trip: an airline that doesn't fly the route, a regional connector for another market. Agoda and ShopBack return text leads, prices with links or cashback, rather than offers, so run them only when the user asks for them, and mention their leads under the list.

- Give every source the same trip: airports, dates, travelers with children's ages, cabin and the trip's currency where its flags take one. Ryanair prices one adult; the merge labels its fares per adult for a larger party.

## Run the sources at once

- Run the chosen CLI searches in one `exec` call, each in the background into its own file with a `timeout` of 25 seconds, then `wait`, so the slowest source bounds the wait once. Each source's search command, flags and output file option come from its connector doc; the pattern is the same for all of them.

- Start the Google Flights browser task in that same step, so nothing waits for it.
<!-- gflights-one-list-only:start -->

- The browse receipt says when the runtime reads the search itself and reports within about a minute, two at most, with trips or without. Then wait for its report: keep every source's file, end the turn with the acknowledgment the chat guidance allows, which names no source, and no list, and build the one list when the report arrives. When the receipt says nothing of the kind, or no browser task could start, show the connectors' list as soon as they return, as below.
<!-- gflights-one-list-only:end -->

```sh
timeout 25 FIRST_SOURCE_SEARCH_COMMAND > /tmp/stn-dub-first.json 2> /tmp/stn-dub-first.txt &
timeout 25 SECOND_SOURCE_SEARCH_COMMAND --json-output-file /tmp/stn-dub-second.json &
wait
```

- One search per source per request. A source that fails, times out, is rate limited or finds nothing is left out of the merge and noted in the reply. Don't retry it in a loop, search it again with a changed query to get around a limit, or open its website to replace a refused call. Each source's own docs say how its failures read.

## Merge the sources

- Merge the files with `flights merge` as [Merge the sources](merge.md) describes: the same flights appear once, every trip has its booking route, and the kept trips' finished rows point at the files. <!-- gflights-one-list-only:start -->While a read the runtime takes is running, merge once, when it reports, with its file and every other source's, and show that one list. Otherwise show<!-- gflights-one-list-only:end --><!-- gflights-one-list-off-only:start -->Show<!-- gflights-one-list-off-only:end --> the merged list as soon as the CLI sources return. A browser read still running is merged when it reports, and that guide says what follows.

- The traveler never transacts with Duffel or Google Flights, so a good reply names airlines, flights, prices and where each one books, and doesn't name those intermediaries, including when it says where a fact came from or why a search failed. A row that books on easyJet, Ryanair, Despegar or an airline's own site names that seller on its button.

- For a request for an exact flight, the trip shown is one that carries that flight number. Schedule data shows a flight operates, not that it can be booked, and a different flight is a different request.

- A flight search is short enough to need no todo list, and its results and picks change quickly, so they become memories only when the user asks.

## Verify comparable offers

- A connector's offer is the seller's own price and needs no check. A Despegar trip routed to its airline's site carries Despegar's quote, not the airline's: say so, and the airline confirms the price at booking. A browser trip Duffel matched carries Duffel's price.
- The airline confirms any other browser trip's price at checkout, so don't open sellers or booking pages to verify the list. When a browser trip's `decision.verify_price` is true, Google Flights' price for that airline often differs from the airline's own: say the price is to be confirmed, and confirm it with Duffel or on the airline's site before calling it final.

- Whole itineraries compare cleanly: a one-way price set against a round-trip total, or a quietly changed airport, date or cabin, misleads the choice.

- Price a round trip as one round-trip fare from a round-trip search. Two one-way prices added together aren't a round-trip quote, and the round trip can cost less, so search the round trip rather than adding one-way fares. When the return isn't confirmed, price the likeliest return as a round trip and say which return you assumed. Present one-way tickets bought separately only as split tickets, with their caveat.

- Check the cabin on every segment. A business-class label can include an economy leg, so describe a mixed cabin as mixed.

- Compare bags, seats, change and refund terms, and who services the ticket afterward. Count the bags and seats this traveler will need before calling a fare the cheapest; a fare that already includes them adds no fee. An unknown term is neither restrictive nor flexible: a Ryanair or easyJet fare states no bag or seat, which its booking page adds.

- Treat separate tickets and self-transfers as their own kind of trip. Account for collecting and rechecking bags, transit entry rules, connection time and a missed connection that no airline will protect, and label them clearly.

- A connection in a country other than the destination can have its own entry requirements. When a traveler may not meet them, say so under the list and include a comparable trip that avoids that connection.

## Rank for this traveler

- Compare what each option costs this traveler for this trip, not the headline fare, together with total travel time within the requested cabin. A fare without a bag or seat they need costs more than it shows, and status can make a pricier carrier the better deal. When the shortest practical trip and the cheapest worthwhile trip differ, show both and say what the extra money or time buys.

- Drop any option that costs more and takes longer than another with equivalent terms. Then weigh the number of legs, ground transfers, arrival time, connection reliability and flexibility.

- Show three to five complete trips chosen from the merged `lines`, each there for a reason: the cheapest, the best fit for this trip's needs, and any that buy clearly more for a little more, such as a nonstop, a better arrival time, a checked bag or a flexible fare on the same flights. A round trip is shown as complete round trips, both directions with one total, and only nonstop trips when the user asked for direct flights.

- Judge "a little more" against the ticket price and what the traveler has shown about price: a stated budget, past choices, the cabin and the trip's purpose. State a difference and what it buys rather than calling it small. When their price sensitivity is unclear, show both and let them choose.

- A fare is the lowest found among the sources checked, which is different from the lowest available anywhere. When an airline that flies the route wasn't checked, such as one no source sells, name it.

- Stop when the leading options are verified with their sellers and more searching is unlikely to change the choice. When a missing carrier could change it, run the targeted search its source's docs describe, then offer the airline's site.

- A claim about entry, transit, visas or airport procedures on a trip follows [travel fact verification](/opt/muse/skills/trip-planning/references/travel-fact-verification.md): check it for the exact journey and traveler, and while the deciding fact is unverified, say so and keep the advice that depends on it conditional.

## Present the flight list

- Load the `widget` namespace with `tool_search.load_tool_namespace`, and show the options as a native flight list with `widget.create_list_widget`: one flight row per chosen trip, using its `trips[].row` from the merge unchanged, with its `flight_action`, so every button says where that trip books. Set no list-level `flight_action` for a list that books. When the tool is absent or a valid call returns an explicit unsupported or rendering error, the merge's `lines` read well as a short list, with where each trip books. [Flight rows](flight-rows.md) covers the rows and the See all view.

- The native list is also the answer when the traveler asks to see the options as a page, an app or a space they can click through: its See all view opens beside the chat with every row and its booking button, which a page Muse builds can't carry and would stop keeping current. Say that the list is that page rather than building one.

- Create the list in the main conversation and reply with one message: the list's embed token first, then one short paragraph. Put the search assumptions, such as travelers, cabin or a time filter, in the list's subtitle. Notes the sources' docs require, such as a failed source, incomplete coverage or split tickets with their caveat, follow the paragraph in the same message.

- In that paragraph, recommend one trip and say why it fits this traveler's needs, such as their arrival time, bags, airline or budget, then give the main tradeoff of one or two alternatives in a clause each. The cards already show times, prices, stops and bags, so mention them only where they decide the choice, and leave the booking prompt to the cards' button.

- Text before the list splits the answer into separate messages. Before a slow search, follow the chat's acknowledgment guidance; only when no reaction is available, send a short note before the search starts.

- Offer a choice between flights as flight rows, which show each trip's fares and where it books, including in a later update about the same trip. When a reply instead asks the user to pick flights with `muse.create_options`, label each option with that trip's own fare. A total that adds a hotel, car or other costs is a trip total: give it in the message text with its parts, rather than in a flight's label.

- With more than one traveler, follow each flight price you write, in the text or an option's label, with "total" or "per traveler", matching what that amount covers. If the source doesn't say which, say so instead of guessing. With one traveler, give the price alone.

- Each row is a complete trip, a round trip included, so one list covers it. For a trip that is still being planned, put this action on the final list instead of the rows' booking actions, leave each row's own `flight_action` out since a row's action replaces the list's, and return the selection to Trip Planning:

```json
{
  "cta_text": "Add to plan",
  "response_message_prefix": "Add this flight to my trip plan:"
}
```

- Once the user picks a flight to book, [booking](booking.md) covers routing the tapped trip, where to buy, the final review and the confirmation.
