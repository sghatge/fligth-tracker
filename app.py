import streamlit as st
import pandas as pd

st.set_page_config(page_title="Mumbai ⇄ London Family Flight Tracker", page_icon="✈️", layout="wide")

st.markdown("""
<style>
.main {background:#f7f9fc}
.hero {padding:1.25rem 1.5rem;border-radius:16px;background:linear-gradient(115deg,#102a43,#245b78);color:white;margin-bottom:1rem}
.hero h1 {color:white;margin:0;font-size:2rem}
.hero p {color:#e6f1f7;margin:.35rem 0 0}
.metric {background:white;padding:1rem;border-radius:12px;border:1px solid #e5eaf0}
.status-indicator {background:#fff2d6;color:#805600;padding:4px 8px;border-radius:6px;font-weight:600}
.small-note {color:#52606d;font-size:.9rem}
</style>
<div class="hero">
<h1>✈️ Mumbai ⇄ London | Family Flight Tracker</h1>
<p>2 adults + Ryan (11) · Economy · Nonstop only · Mumbai (BOM) ⇄ London Heathrow (LHR)</p>
</div>
""", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)
for col,label,value in [
    (c1,"Outbound options","11 & 12 Dec 2026"),
    (c2,"Return date","4 Jan 2027"),
    (c3,"Travellers","3 passengers"),
    (c4,"Fare verification","Pending live quote"),
]:
    with col:
        st.markdown(f'<div class="metric"><div class="small-note">{label}</div><h3>{value}</h3></div>', unsafe_allow_html=True)

st.warning("No exact-date, three-passenger, nonstop round-trip fare is confirmed. Timings and calendar prices below are reference evidence only—not a bookable quote.")

tab_flights, tab_evidence, tab_cost, tab_check = st.tabs([
    "✈️ Flights", "🔎 Price evidence", "🧮 Family cost calculator", "✅ Before you book"
])

flights = [
    ["Fri 11 Dec 2026","Air India","AI129","06:15","11:05","AI130 / AI128","Verify","Verify","Nonstop","Indicator only","https://www.airindia.com/"],
    ["Sat 12 Dec 2026","Air India","AI129","06:15","11:05","AI130 / AI128","Verify","Verify","Nonstop","Indicator only","https://www.airindia.com/"],
    ["Sat 12 Dec 2026","Virgin Atlantic","VS359","05:15","10:15","VS354 / VS358","Verify","Verify","Nonstop","Not priced","https://www.virginatlantic.com/"],
    ["Sat 12 Dec 2026","Virgin Atlantic","VS355","10:40","15:40","VS354 / VS358","Verify","Verify","Nonstop","Not priced","https://www.virginatlantic.com/"],
    ["Sat 12 Dec 2026","British Airways","BA138","02:15","07:05","BA199 / BA139","Verify","Verify","Nonstop","Not priced","https://www.britishairways.com/"],
    ["Sat 12 Dec 2026","British Airways","BA134","07:40","12:35","BA199 / BA139","Verify","Verify","Nonstop","Not priced","https://www.britishairways.com/"],
    ["Sat 12 Dec 2026","British Airways","BA198","13:10","18:20","BA199 / BA139","Verify","Verify","Nonstop","Not priced","https://www.britishairways.com/"],
]
with tab_flights:
    st.subheader("Outbound candidates and return references")
    st.caption("Tracker time = time captured in the family tracker. Timetable time = candidate schedule reference. Confirm both legs directly with the airline.")
    df = pd.DataFrame(flights, columns=["Outbound date","Airline","Outbound flight","Tracker departure","Tracker arrival","Return flight candidate","Return departure","Return arrival","Stops","Fare status","Airline website"])
    st.dataframe(df, use_container_width=True, hide_index=True,
                 column_config={"Airline website":st.column_config.LinkColumn("Book / verify",display_text="Airline site")})
    st.markdown("**Return:** Monday 4 January 2027. Return flight candidates are shown above; exact operating flight, Heathrow departure and Mumbai arrival must be checked for the selected date.")
    st.markdown("**Baggage target:** 1 checked bag of 23 kg per traveller. Confirm the fare family and cabin baggage allowance before payment.")

evidence = [
    ["MakeMyTrip","11 Dec 2026 outbound calendar","₹24,420 per passenger","Date-specific calendar indicator; airline and nonstop status for this fare are not confirmed.","https://www.makemytrip.com/international-flights/mumbai-london-flight-schedule.html"],
    ["MakeMyTrip","4 Jan 2027 return calendar","₹68,714 per passenger","One-way calendar indicator; nonstop routing and Heathrow inventory are unverified.","https://www.makemytrip.com/international-flights/mumbai-london-flight-schedule.html"],
    ["Skyscanner","Mumbai–Heathrow route snapshot","From ₹41,793 return","Generic route estimate; may use different dates or one-stop itineraries.","https://www.skyscanner.co.in/routes/bom/lhr/mumbai-to-london-heathrow.html"],
    ["Trip.com","11 Dec 2026 outbound BOM–LHR","£193 displayed","Date-specific outbound display for Air India direct; not a confirmed three-person return quote.","https://uk.trip.com/flights/mumbai-to-london/airfares-bom-lon/?locale=en_gb&sort=price&triptype=0"],
    ["Air India","Official airline booking","Live quote required","Best place to confirm passenger ages, exact flights, baggage, fare rules and final payment total.","https://www.airindia.com/"],
]
with tab_evidence:
    st.subheader("What the available price evidence does—and does not—prove")
    ev = pd.DataFrame(evidence,columns=["Source","Scope checked","Observed price / result","Why it is not a quote for this trip","Source link"])
    st.dataframe(ev,use_container_width=True,hide_index=True,
                 column_config={"Source link":st.column_config.LinkColumn("Open source",display_text="View")})
    st.info("The ₹24,420 + ₹68,714 calendar arithmetic equals ₹93,134 per passenger, or ₹2,79,402 for three only if identical inventory and pricing applied. This is not a confirmed nonstop family fare. Do not use it as a booking price.")

with tab_cost:
    st.subheader("Enter live fares to calculate the family total")
    st.caption("Enter the fare shown at checkout for each passenger type. Leave blank until verified; the app will not invent a price.")
    left,right = st.columns(2)
    with left:
        st.markdown("**Outbound — per passenger**")
        out_adult = st.number_input("Outbound fare per adult (₹)",min_value=0,step=500,value=0,key="oa")
        out_child = st.number_input("Outbound fare for Ryan (₹)",min_value=0,step=500,value=0,key="oc")
    with right:
        st.markdown("**Return — per passenger**")
        ret_adult = st.number_input("Return fare per adult (₹)",min_value=0,step=500,value=0,key="ra")
        ret_child = st.number_input("Return fare for Ryan (₹)",min_value=0,step=500,value=0,key="rc")
    fees = st.number_input("Whole-family taxes / seats / baggage / payment fees not already included (₹)",min_value=0,step=500,value=0,key="fees")
    out_ready = out_adult > 0 and out_child > 0
    ret_ready = ret_adult > 0 and ret_child > 0
    if out_ready and ret_ready:
        outbound_total = out_adult*2 + out_child
        return_total = ret_adult*2 + ret_child
        total = outbound_total + return_total + fees
        a,b,c = st.columns(3)
        a.metric("Outbound family total",f"₹{outbound_total:,.0f}")
        b.metric("Return family total",f"₹{return_total:,.0f}")
        c.metric("Estimated all-in family total",f"₹{total:,.0f}")
        st.caption("Calculation uses 2 adult fares + 1 child fare for each direction, plus the additional whole-family fees entered. Confirm whether taxes and baggage are already included to avoid double counting.")
    else:
        st.metric("Family trip total","—")
        st.caption("Enter both adult and child fares for outbound and return to calculate. No default fare is assumed.")

checks = [
    "Confirm exact-date operation and availability for 11 Dec and/or 12 Dec outbound, plus 4 Jan return.",
    "Obtain one checkout quote for all 3 passengers (2 adults + Ryan) on the same itinerary.",
    "Enter Ryan’s correct age and date of birth; verify age on the return date and airline child-fare rules.",
    "Confirm 1 × 23 kg checked bag per traveller, cabin baggage and any fare-family restrictions.",
    "Compare Air India, Virgin Atlantic and British Airways on the same dates and passenger details.",
    "Review taxes, seat selection, payment fees, cancellation and date-change penalties.",
    "Check passenger names against passports and verify all travel documents before payment.",
]
with tab_check:
    st.subheader("Booking readiness checklist")
    st.caption("Tick each item only after it has been verified.")
    done = 0
    for i,item in enumerate(checks):
        if st.checkbox(item,key=f"check_{i}"):
            done += 1
    st.progress(done/len(checks))
    st.write(f"**{done} of {len(checks)} checks complete**")
    if done == len(checks):
        st.success("Checklist complete. Reconfirm the final checkout amount and itinerary before paying.")
    else:
        st.warning("Do not book until the remaining checks are completed.")

st.divider()
st.caption("Flight tracker is a decision-support worksheet, not a live booking engine. Flight schedules, inventory, fares and baggage terms can change. Verify with the airline before purchase.")
