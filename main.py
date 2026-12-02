import pandas as pd
#1
df = pd.read_csv("demografia.csv",
                 sep=",",
                 decimal=".",
                 na_values=[".", "NA", "n/a", "NaN"])

print(df)

#2
indeks = df["2022"].idxmax()

kraj = df.loc[indeks, "KRAJE"]
przyrost = df.loc[indeks, "2022"]

print("Kraj:", kraj)
print("Przyrost ludności:", przyrost)


#3
maksymalne = df.drop(columns=["KRAJE"]).max()

rok = maksymalne.idxmax()
indeks = df[rok].idxmax()

kraj = df.loc[indeks, "KRAJE"]
przyrost = df.loc[indeks, rok]

print("Kraj:", kraj)
print("Rok:", rok)
print("Przyrost ludności:", przyrost)

#4
pracownicy = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
})

#a
print(pracownicy[pracownicy["Pensja"] > 5000])

#b
print(pracownicy.sort_values("Wiek"))

#c
print(pracownicy.groupby("Stanowisko")["Pensja"].mean())

#d
awanse = pd.DataFrame({
    "ID": [2, 4],
    "Nowe stanowisko": ["Starszy programista", "Manager"]
})

pracownicy = pracownicy.merge(awanse, on="ID", how="left")
print(pracownicy)

#e
pracownicy.to_csv("pracownicy.csv", index=False)

#f
wczytane = pd.read_csv("pracownicy.csv")
print(wczytane)

print("Poprawność:", pracownicy.equals(wczytane))


#5
studenci = pd.DataFrame({
    "nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25]
})

#a
print(studenci[studenci["Ocena"] > 4])

#b
print(studenci.sort_values("Wiek"))

#c
print(studenci.groupby("Ocena")["Wiek"].mean())

#d
poprawa = pd.DataFrame({
    "nr_albumu": [5],
    "Ocena z poprawy": [4.0]
})

studenci = studenci.merge(poprawa, on="nr_albumu", how="left")
print(studenci)

#e
studenci.to_csv("studenci.csv", index=False)

#f
wczytane = pd.read_csv("studenci.csv")
print(wczytane)

print("Poprawność:", studenci.equals(wczytane))

#g
nowy = pd.DataFrame({
    "nr_albumu": [6],
    "Imię": ["Piotr"],
    "Nazwisko": ["Wójcik"],
    "Ocena": [5.0],
    "Wiek": [22]
})

studenci = pd.concat([studenci, nowy], ignore_index=True)
print(studenci)

#h
print(studenci["Ocena"].unique())

#i
print("Liczba ocen 5:", (studenci["Ocena"] == 5).sum())
