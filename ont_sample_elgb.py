print("Hello, welcome to Sample Eligibility Test for Nanopore Sequencing")
print("This test is based on your DNA concentration and purity")
print("To proceed, please fill in the following form")

while True:

    DNA_conc = float(input("DNA concentration (ng/µL):"))
    Purity = float(input("A260_280:"))

    if DNA_conc>=50 and 1.7<=Purity<=2.0: 
        print("Congratulations! Your sample is ELIGIBLE for Nanopore Sequencing.")
        break
    elif DNA_conc>=50 and Purity>2.0: 
        print("Oh no! Your DNA might've been contaminated with RNA, you might need to redo your experiment.")
        break
    elif DNA_conc>=50 and Purity<1.7:
        print("Oh no! Your DNA might've been contaminated with protein, you might need to redo your experiment.")
        break     
    elif 0<=DNA_conc<50 and 1.7<=Purity<=2.0:
        print("Oh no! Your DNA is too little for Nanopore Sequencing.")
        break
    elif 0<=DNA_conc<50 and Purity>2.0:
        print("Your sample is NOT ELIGIBLE for Nanopore Sequencing.")
        break
    elif 0<=DNA_conc<50 and Purity<1.7:
        print("Your sample is NOT ELIGIBLE for Nanopore Sequencing.")
        break
    else: print("Invalid input of number. Please try again!")

print("Thank you for using our service. Have a pore-fect day! ;)")