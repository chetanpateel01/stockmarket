import yfinance as yf
import pandas as pd
import numpy as np

# ==================================
# SETTINGS
# ==================================

TOP_BUY = 20
TOP_HOLD = 30

stocks = [
  "360ONE.NS",
"ABB.NS",
"ACC.NS",
"ACMESOLAR.NS",
"AIAENG.NS",
"APLAPOLLO.NS",
"AUBANK.NS",
"AWL.NS",
"AADHARHFC.NS",
"AARTIIND.NS",
"AAVAS.NS",
"ABBOTINDIA.NS",
"ACE.NS",
"ACUTAAS.NS",
"ADANIENSOL.NS",
"ADANIENT.NS",
"ADANIGREEN.NS",
"ADANIPORTS.NS",
"ADANIPOWER.NS",
"ATGL.NS",
"ABCAPITAL.NS",
"ABREL.NS",
"ABSLAMC.NS",
"CPPLUS.NS",
"AEGISLOG.NS",
"AEGISVOPAK.NS",
"AETHER.NS",
"AFCONS.NS",
"AFFLE.NS",
"AJANTPHARM.NS",
"ALKEM.NS",
"ABDL.NS",
"ARE&M.NS",
"AMBER.NS",
"AMBUJACEM.NS",
"ANANDRATHI.NS",
"ANANTRAJ.NS",
"ANGELONE.NS",
"ANTHEM.NS",
"ANURAS.NS",
"APARINDS.NS",
"APOLLOHOSP.NS",
"APOLLOTYRE.NS",
"APTUS.NS",
"ASAHIINDIA.NS",
"ASHOKLEY.NS",
"ASIANPAINT.NS",
"ASTERDM.NS",
"ASTRAL.NS",
"ATHERENERG.NS",
"ATUL.NS",
"AUROPHARMA.NS",
"AIIL.NS",
"AVANTIFEED.NS",
"DMART.NS",
"AXISBANK.NS",
"AZAD.NS",
"BEML.NS",
"BLS.NS",
"BSE.NS",
"BAGMANE.NS",
"BAJAJ-AUTO.NS",
"BAJFINANCE.NS",
"BAJAJFINSV.NS",
"BAJAJHLDNG.NS",
"BAJAJHFL.NS",
"BALKRISIND.NS",
"BALRAMCHIN.NS",
"BANDHANBNK.NS",
"BANKBARODA.NS",
"BANKINDIA.NS",
"MAHABANK.NS",
"BATAINDIA.NS",
"BELRISE.NS",
"BERGEPAINT.NS",
"BHARATCOAL.NS",
"BDL.NS",
"BEL.NS",
"BHARATFORG.NS",
"BHEL.NS",
"BPCL.NS",
"BHARTIARTL.NS",
"BHARTIHEXA.NS",
"GROWW.NS",
"BIOCON.NS",
"BSOFT.NS",
"BBOX.NS",
"BLUESTARCO.NS",
"BOSCHLTD.NS",
"FIRSTCRY.NS",
"BRIGADE.NS",
"BRITANNIA.NS",
"BIRET.NS",
"CCL.NS",
"CESC.NS",
"CGPOWER.NS",
"CIEINDIA.NS",
"CRISIL.NS",
"CANFINHOME.NS",
"CANBK.NS",
"CANHLIFE.NS",
"CAPLIPOINT.NS",
"CGCL.NS",
"CARBORUNIV.NS",
"CARTRADE.NS",
"CASTROLIND.NS",
"CEATLTD.NS",
"CEMPRO.NS",
"CENTRALBK.NS",
"CDSL.NS",
"CMPDI.NS",
"CHAMBLFERT.NS",
"CHENNPETRO.NS",
"CHOICEIN.NS",
"CHOLAHLDNG.NS",
"CHOLAFIN.NS",
"CIPLA.NS",
"CUB.NS",
"CLEANMAX.NS",
"CLEAN.NS",
"COALINDIA.NS",
"COCHINSHIP.NS",
"COFORGE.NS",
"COHANCE.NS",
"COLPAL.NS",
"CAMS.NS",
"CONCORDBIO.NS",
"CONCOR.NS",
"COROMANDEL.NS",
"CRAFTSMAN.NS",
"CREDITACC.NS",
"CROMPTON.NS",
"CUMMINSIND.NS",
"CUPID.NS",
"CYIENT.NS",
"DLF.NS",
"DOMS.NS",
"DABUR.NS",
"DALBHARAT.NS",
"DATAPATTNS.NS",
"DEEPAKFERT.NS",
"DEEPAKNTR.NS",
"DELHIVERY.NS",
"DEVYANI.NS",
"DIVISLAB.NS",
"DIXON.NS",
"LALPATHLAB.NS",
"DRREDDY.NS",
"DUMMYHEG.NS",
"EIDPARRY.NS",
"EIHOTEL.NS",
"EMBASSY.NS",
"EICHERMOT.NS",
"ELECON.NS",
"ELGIEQUIP.NS",
"EMAMILTD.NS",
"EMCURE.NS",
"EMMVEE.NS",
"ENDURANCE.NS",
"ENGINERSIN.NS",
"ESCORTS.NS",
"ETERNAL.NS",
"EXIDEIND.NS",
"NYKAA.NS",
"FEDERALBNK.NS",
"FACT.NS",
"FINCABLES.NS",
"FSL.NS",
"FIVESTAR.NS",
"FORCEMOT.NS",
"FORTIS.NS",
"FRACTAL.NS",
"GAIL.NS",
"GVT&D.NS",
"GMRAIRPORT.NS",
"GABRIEL.NS",
"GALLANTT.NS",
"GRSE.NS",
"GICRE.NS",
"GILLETTE.NS",
"GLAND.NS",
"GLAXO.NS",
"GLENMARK.NS",
"MEDANTA.NS",
"GPIL.NS",
"GODFRYPHLP.NS",
"GODREJCP.NS",
"GODREJIND.NS",
"GODREJPROP.NS",
"GRANULES.NS",
"GRAPHITE.NS",
"GRASIM.NS",
"GRAVITA.NS",
"GESHIP.NS",
"FLUOROCHEM.NS",
"GMDCLTD.NS",
"HBLENGINE.NS",
"HCLTECH.NS",
"HDBFS.NS",
"HDFCAMC.NS",
"HDFCBANK.NS",
"HDFCLIFE.NS",
"HEGAM.NS",
"HFCL.NS",
"HAVELLS.NS",
"HEROMOTOCO.NS",
"HEXT.NS",
"HSCL.NS",
"HINDALCO.NS",
"HAL.NS",
"HINDCOPPER.NS",
"HINDPETRO.NS",
"HINDUNILVR.NS",
"HINDZINC.NS",
"POWERINDIA.NS",
"HOMEFIRST.NS",
"HONASA.NS",
"HONAUT.NS",
"HUDCO.NS",
"HYUNDAI.NS",
"ICICIBANK.NS",
"ICICILIFE.NS",
"ICICIGI.NS",
"ICICIAMC.NS",
"IDBI.NS",
"IDFCFIRSTB.NS",
"IFCI.NS",
"IIFL.NS",
"INOXINDIA.NS",
"IRB.NS",
"IRCON.NS",
"ITCHOTELS.NS",
"ITC.NS",
"ITI.NS",
"INDIACEM.NS",
"INDIAMART.NS",
"INDIANB.NS",
"IEX.NS",
"INDHOTEL.NS",
"IOC.NS",
"IOB.NS",
"IRCTC.NS",
"IRFC.NS",
"IREDA.NS",
"IGL.NS",
"INDUSTOWER.NS",
"INDUSINDBK.NS",
"NAUKRI.NS",
"INFY.NS",
"INOXWIND.NS",
"INTELLECT.NS",
"INDIGO.NS",
"IGIL.NS",
"IKS.NS",
"IPCALAB.NS",
"JKCEMENT.NS",
"JBMA.NS",
"JKTYRE.NS",
"JMFINANCIL.NS",
"JSWCEMENT.NS",
"JSWENERGY.NS",
"JSWINFRA.NS",
"JSWSTEEL.NS",
"JAINREC.NS",
"JPPOWER.NS",
"J&KBANK.NS",
"JINDALSAW.NS",
"JSL.NS",
"JINDALSTEL.NS",
"JIOFIN.NS",
"JUBLFOOD.NS",
"JUBLINGREA.NS",
"JWL.NS",
"JYOTICNC.NS",
"KPRMILL.NS",
"KEI.NS",
"KPITTECH.NS",
"KSB.NS",
"KAJARIACER.NS",
"KPIL.NS",
"KALYANKJIL.NS",
"KARURVYSYA.NS",
"KAYNES.NS",
"KEC.NS",
"KFINTECH.NS",
"KIRLOSBROS.NS",
"KIRLOSENG.NS",
"KOTAKBANK.NS",
"KIMS.NS",
"LTF.NS",
"LTTS.NS",
"LGEINDIA.NS",
"LICHSGFIN.NS",
"LTFOODS.NS",
"LTM.NS",
"LT.NS",
"LAURUSLABS.NS",
"LEMONTREE.NS",
"LENSKART.NS",
"LICI.NS",
"LINDEINDIA.NS",
"LLOYDSME.NS",
"LODHA.NS",
"LUPIN.NS",
"MMTC.NS",
"MRF.NS",
"MTARTECH.NS",
"MGL.NS",
"M&MFIN.NS",
"M&M.NS",
"MANAPPURAM.NS",
"MRPL.NS",
"MANKIND.NS",
"MARICO.NS",
"MARUTI.NS",
"MFSL.NS",
"MAXHEALTH.NS",
"MAZDOCK.NS",
"MEESHO.NS",
"MINDACORP.NS",
"MSUMI.NS",
"MOTILALOFS.NS",
"MPHASIS.NS",
"MCX.NS",
"MUTHOOTFIN.NS",
"NATCOPHARM.NS",
"NBCC.NS",
"NCC.NS",
"NHPC.NS",
"NLCINDIA.NS",
"NMDC.NS",
"NSLNISP.NS",
"NTPCGREEN.NS",
"NTPC.NS",
"NH.NS",
"NATIONALUM.NS",
"NAVA.NS",
"NAVINFLUOR.NS",
"NESTLEIND.NS",
"NETWEB.NS",
"NEULANDLAB.NS",
"NAM-INDIA.NS",
"NUVAMA.NS",
"NUVOCO.NS",
"OBEROIRLTY.NS",
"ONGC.NS",
"OIL.NS",
"OLAELEC.NS",
"OLECTRA.NS",
"PAYTM.NS",
"ONESOURCE.NS",
"OFSS.NS",
"POLICYBZR.NS",
"PCBL.NS",
"PGEL.NS",
"PIIND.NS",
"PNBHOUSING.NS",
"PTCIL.NS",
"PVRINOX.NS",
"PAGEIND.NS",
"PARADEEP.NS",
"PATANJALI.NS",
"PERSISTENT.NS",
"PETRONET.NS",
"PHOENIXLTD.NS",
"PWL.NS",
"PIDILITIND.NS",
"PINELABS.NS",
"PIRAMALFIN.NS",
"PPLPHARMA.NS",
"POLYMED.NS",
"POLYCAB.NS",
"POONAWALLA.NS",
"PFC.NS",
"POWERGRID.NS",
"PREMIERENE.NS",
"PRESTIGE.NS",
"PFOCUS.NS",
"PRIVISCL.NS",
"PNB.NS",
"RRKABEL.NS",
"RBLBANK.NS",
"RECLTD.NS",
"RHIM.NS",
"RITES.NS",
"RADICO.NS",
"RVNL.NS",
"RAILTEL.NS",
"RAINBOW.NS",
"RKFORGE.NS",
"REDINGTON.NS",
"RELIANCE.NS",
"RPOWER.NS",
"RUBICON.NS",
"SBICARD.NS",
"SBILIFE.NS",
"SJVN.NS",
"SHRIPISTON.NS",
"SRF.NS",
"SAGILITY.NS",
"SAILIFE.NS",
"SAMMAANCAP.NS",
"MOTHERSON.NS",
"SANSERA.NS",
"SARDAEN.NS",
"SCHAEFFLER.NS",
"SCHNEIDER.NS",
"SCI.NS",
"SHREECEM.NS",
"SHRIRAMFIN.NS",
"SHYAMMETL.NS",
"ENRIN.NS",
"SIEMENS.NS",
"SIGNATURE.NS",
"SOBHA.NS",
"SOLARINDS.NS",
"SONACOMS.NS",
"STARHEALTH.NS",
"SBIN.NS",
"SAIL.NS",
"STLTECH.NS",
"SUMICHEM.NS",
"SUNPHARMA.NS",
"SUNTV.NS",
"SUNDARMFIN.NS",
"SUPREMEIND.NS",
"SUZLON.NS",
"SWANCORP.NS",
"SWIGGY.NS",
"SYNGENE.NS",
"SYRMA.NS",
"TBOTEK.NS",
"TDPOWERSYS.NS",
"TVSMOTOR.NS",
"TATACAP.NS",
"TATACHEM.NS",
"TATACOMM.NS",
"TCS.NS",
"TATACONSUM.NS",
"TATAELXSI.NS",
"TATAINVEST.NS",
"TMCV.NS",
"TMPV.NS",
"TATAPOWER.NS",
"TATASTEEL.NS",
"TATATECH.NS",
"TTML.NS",
"TECHM.NS",
"TECHNOE.NS",
"TEGA.NS",
"TEJASNET.NS",
"TENNIND.NS",
"THANGAMAYL.NS",
"NIACL.NS",
"RAMCOCEM.NS",
"THERMAX.NS",
"TIMKEN.NS",
"TITAGARH.NS",
"TITAN.NS",
"TORNTPHARM.NS",
"TORNTPOWER.NS",
"TARIL.NS",
"TRENT.NS",
"TRIDENT.NS",
"TRITURBINE.NS",
"TIINDIA.NS",
"UCOBANK.NS",
"UNOMINDA.NS",
"UPL.NS",
"UTIAMC.NS",
"ULTRACEMCO.NS",
"UNIONBANK.NS",
"UBL.NS",
"UNITDSPR.NS",
"URBANCO.NS",
"USHAMART.NS",
"VTL.NS",
"VBL.NS",
"VAML.NS",
"VISL.NS",
"VEDL.NS",
"VOGL.NS",
"VEDPOWER.NS",
"VIJAYA.NS",
"VMM.NS",
"IDEA.NS",
"VOLTAS.NS",
"WAAREEENER.NS",
"WELCORP.NS",
"WELSPUNLIV.NS",
"WHIRLPOOL.NS",
"WIPRO.NS",
"WOCKPHARMA.NS",
"YESBANK.NS",
"ZFCVINDIA.NS",
"ZEEL.NS",
"ZENTEC.NS",
"ZENSARTECH.NS",
"ZYDUSLIFE.NS",
"ZYDUSWELL.NS",
"ECLERX.NS"
]

# ==================================
# RSI
# ==================================

def calculate_rsi(close, period=14):
    delta = close.diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    return 100 - (100 / (1 + rs))


# ==================================
# MOMENTUM CALCULATION
# ==================================

results = []
# Nifty 50 Benchmark

nifty = yf.download(
    "^NSEI",
    period="2y",
    auto_adjust=True,
    progress=False
)

nifty_close = nifty["Close"].squeeze()

nifty_12m_return = (
    (nifty_close.iloc[-1] / nifty_close.iloc[-252]) - 1
) * 100

nifty_6m_return = (
    (nifty_close.iloc[-1] / nifty_close.iloc[-126]) - 1
) * 100

nifty_3m_return = (
    (nifty_close.iloc[-1] / nifty_close.iloc[-63]) - 1
) * 100

print("Nifty 12M Return:", round(nifty_12m_return, 2))
for stock in stocks:

    try:

        df = yf.download(
            stock,
            period="2y",
            auto_adjust=True,
            progress=False
        )

        if len(df) < 300:
            continue


        close = df["Close"].squeeze()
        volume = df["Volume"].squeeze()

        current_price = close.iloc[-1]

        dma50 = close.rolling(50).mean().iloc[-1]
        dma200 = close.rolling(200).mean().iloc[-1]

        rsi = calculate_rsi(close).iloc[-1]

        # 12-month momentum
        momentum_12m = (
            (current_price / close.iloc[-252]) - 1
        ) * 100

        # 6 month momentum
        momentum_6m = (
            (current_price / close.iloc[-126]) - 1
        ) * 100
        # 6 month momentum
        momentum_3m = (
                              (current_price / close.iloc[-63]) - 1
                      ) * 100

        rs_12m = momentum_12m - nifty_12m_return
        rs_6m = momentum_6m - nifty_6m_return
        rs_3m = momentum_3m - nifty_3m_return
        # 20 day VWAP
        vwap20 = (
            (close.tail(20) * volume.tail(20)).sum()
            / volume.tail(20).sum()
        )

        # combined score
        # score = (
        #     (0.7 * momentum_12m)
        #     + (0.3 * momentum_6m)
        # )
        score = (
                0.25 * momentum_12m
                + 0.20 * momentum_6m
                + 0.10 * momentum_3m
                + 0.10 * rsi
                + 0.20 * rs_12m
                + 0.10 * rs_6m
                + 0.05 * rs_3m
        )
        if (
            current_price > dma200
            and dma50 > dma200
            and rsi > 50
            and current_price > vwap20
            and rs_12m > 10

        ):

            results.append([
                stock,
                current_price,
                dma50,
                dma200,
                rsi,
               momentum_3m,
               momentum_6m,
               momentum_12m,
               rs_12m,
               score
            ])

    except Exception as e:
        print(f"Error processing {stock}: {e}")

# ==================================
# RANK STOCKS
# ==================================

cols = [
    "Stock",
    "Price",
    "DMA50",
    "DMA200",
    "RSI",
    "Momentum3M",
    "Momentum6M",
    "Momentum12M",
    "RS12M",
    "Score"
]

#momentum_df = pd.DataFrame(results, columns=cols)

momentum_df = pd.DataFrame(results, columns=cols)

momentum_df = momentum_df.sort_values(
    by="Score",
    ascending=False
)

momentum_df["Rank"] = range(
    1,
    len(momentum_df) + 1
)

# ==================================
# WEEKLY PORTFOLIO
# ==================================

buy_list = momentum_df.head(TOP_BUY)

hold_list = momentum_df.head(TOP_HOLD)

print("\n========== BUY LIST ==========")
print(
    buy_list[
        [
            "Rank",
            "Stock",
            "Price",
            "RSI",
          "Momentum3M",
          "Momentum6M",
          "Momentum12M",
          "RS12M",
          "Score"
        ]
    ]
)

print("\n========== HOLD LIST ==========")

print(
    hold_list[
        [
            "Rank",
            "Stock",
            "Price",
            "RSI",
            "Momentum3M",
    "Momentum6M",
    "Momentum12M",
    "RS12M",
    "Score"
        ]
    ]
)

# Save output

buy_list.to_csv(
    "Weekly_Momentum_Buy_List.csv",
    index=False
)

hold_list.to_csv(
    "Weekly_Momentum_Hold_List.csv",
    index=False
)

print("\nFiles Saved Successfully")