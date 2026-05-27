import tkinter as tk
from tkinter import ttk, messagebox


class AppointmentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DocTime")
        self.root.geometry("1180x760")
        self.root.minsize(980, 620)
        self.root.configure(bg="#edf2f7")

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self._configure_styles()

        self.symptom_vars = []
        self.payment_method = tk.StringVar(value="debit")
        self.selected_doctor = tk.StringVar(value="Dr. Kamal")
        self.status_text = tk.StringVar(value="Ready. Complete the form and click Confirm Appointment.")

        self._build_layout()

    def _configure_styles(self):
        self.style.configure("Main.TFrame", background="#edf2f7")
        self.style.configure("Card.TFrame", background="#ffffff", relief="flat")
        self.style.configure("Header.TLabel", background="#edf2f7", foreground="#16324f", font=("Segoe UI", 22, "bold"))
        self.style.configure("SubHeader.TLabel", background="#edf2f7", foreground="#4f6172", font=("Segoe UI", 11))
        self.style.configure("CardTitle.TLabel", background="#ffffff", foreground="#16324f", font=("Segoe UI", 12, "bold"))
        self.style.configure("Body.TLabel", background="#ffffff", foreground="#2c3a47", font=("Segoe UI", 10))
        self.style.configure("Accent.TButton", background="#0f6cbf", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=8)
        self.style.map("Accent.TButton", background=[("active", "#0b5aa0")])
        self.style.configure("Soft.TButton", background="#e2e8f0", foreground="#1f2937", font=("Segoe UI", 10), padding=7)
        self.style.map("Soft.TButton", background=[("active", "#cfd8e3")])
        self.style.configure("Status.TLabel", background="#edf2f7", foreground="#334155", font=("Segoe UI", 10, "italic"))

    def _build_layout(self):
        header = ttk.Frame(self.root, style="Main.TFrame", padding=(18, 14, 18, 6))
        header.pack(fill="x")

        ttk.Label(header, text="Medical Appointment Booking", style="Header.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Complete your details, review symptoms, select doctor and payment, then confirm.",
            style="SubHeader.TLabel"
        ).pack(anchor="w", pady=(4, 0))

        content_wrap = ttk.Frame(self.root, style="Main.TFrame", padding=(18, 10, 18, 8))
        content_wrap.pack(fill="both", expand=True)

        canvas = tk.Canvas(content_wrap, bg="#edf2f7", highlightthickness=0)
        y_scroll = ttk.Scrollbar(content_wrap, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=y_scroll.set)

        y_scroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        content = ttk.Frame(canvas, style="Main.TFrame")
        self.content_window = canvas.create_window((0, 0), window=content, anchor="nw")
        self.content_canvas = canvas

        def _update_scrollregion(_event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def _resize_content_width(event):
            canvas.itemconfigure(self.content_window, width=event.width)

        content.bind("<Configure>", _update_scrollregion)
        canvas.bind("<Configure>", _resize_content_width)

        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)
        content.rowconfigure(1, weight=1)

        self.info_card = self._make_card(content, "Personal Information", 0, 0)
        self.symptoms_card = self._make_card(content, "Symptoms Screening", 0, 1)
        self.doctor_card = self._make_card(content, "Doctor & Time", 1, 0)
        self.payment_card = self._make_card(content, "Payment", 1, 1)

        self._build_personal_info()
        self._build_symptoms()
        self._build_doctor_section()
        self._build_payment_section()

        footer = ttk.Frame(self.root, style="Main.TFrame", padding=(18, 6, 18, 14))
        footer.pack(fill="x")

        ttk.Label(footer, textvariable=self.status_text, style="Status.TLabel").pack(anchor="w", side="left")
        ttk.Button(footer, text="Confirm Appointment", style="Accent.TButton", command=self.confirm_appointment).pack(side="right")

    def _make_card(self, parent, title, row, col):
        card = ttk.Frame(parent, style="Card.TFrame", padding=14)
        card.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)
        ttk.Label(card, text=title, style="CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
        return card

    def _build_personal_info(self):
        form = ttk.Frame(self.info_card, style="Card.TFrame")
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Full Name", style="Body.TLabel").grid(row=0, column=0, sticky="w", pady=5)
        self.e_name = ttk.Entry(form)
        self.e_name.grid(row=0, column=1, sticky="ew", pady=5, padx=(10, 0))

        ttk.Label(form, text="Age", style="Body.TLabel").grid(row=1, column=0, sticky="w", pady=5)
        self.e_age = ttk.Entry(form, width=10)
        self.e_age.grid(row=1, column=1, sticky="w", pady=5, padx=(10, 0))

        ttk.Label(form, text="ID Number", style="Body.TLabel").grid(row=2, column=0, sticky="w", pady=5)
        self.e_id = ttk.Entry(form)
        self.e_id.grid(row=2, column=1, sticky="ew", pady=5, padx=(10, 0))

        ttk.Label(form, text="Phone", style="Body.TLabel").grid(row=3, column=0, sticky="w", pady=5)
        self.e_phone = ttk.Entry(form)
        self.e_phone.grid(row=3, column=1, sticky="ew", pady=5, padx=(10, 0))

        btn_row = ttk.Frame(self.info_card, style="Card.TFrame")
        btn_row.pack(fill="x", pady=(12, 0))
        ttk.Button(btn_row, text="Verify Age", style="Soft.TButton", command=self.verify_age).pack(side="left")

        self.age_message = ttk.Label(self.info_card, text="", style="Body.TLabel")
        self.age_message.pack(anchor="w", pady=(8, 0))

    def _build_symptoms(self):
        ttk.Label(self.symptoms_card, text="Answer each question with Yes or No.", style="Body.TLabel").pack(anchor="w", pady=(0, 6))

        questions = [
            "Anxiety and depression",
            "Sudden weight gain",
            "Constant tiredness or fatigue",
            "Nervousness and irritation",
            "Significant sleep pattern changes",
            "Constant thirst",
            "Very hungry even after eating",
            "Unexplained weight loss",
        ]

        for question in questions:
            row = ttk.Frame(self.symptoms_card, style="Card.TFrame")
            row.pack(fill="x", pady=2)
            var = tk.StringVar(value="No")
            self.symptom_vars.append(var)
            ttk.Label(row, text=question, style="Body.TLabel").pack(side="left", anchor="w")
            ttk.Combobox(row, values=["Yes", "No"], textvariable=var, state="readonly", width=7).pack(side="right")

        ttk.Button(self.symptoms_card, text="Analyze Symptoms", style="Soft.TButton", command=self.check_symptoms).pack(anchor="w", pady=(8, 0))
        self.symptoms_result = ttk.Label(self.symptoms_card, text="", style="Body.TLabel", wraplength=480, justify="left")
        self.symptoms_result.pack(anchor="w", pady=(8, 0))

    def _build_doctor_section(self):
        ttk.Label(self.doctor_card, text="Morning Shift (7:00 AM - 12:00 PM)", style="Body.TLabel").pack(anchor="w")
        self.combo_morning = ttk.Combobox(self.doctor_card, values=["Dr. Kamal", "Dr. Majed"], state="readonly")
        self.combo_morning.current(0)
        self.combo_morning.pack(fill="x", pady=(4, 8))

        ttk.Label(self.doctor_card, text="Afternoon Shift (1:00 PM - 6:00 PM)", style="Body.TLabel").pack(anchor="w")
        self.combo_afternoon = ttk.Combobox(self.doctor_card, values=["Dr. Ehab", "Dr. Yusef"], state="readonly")
        self.combo_afternoon.current(0)
        self.combo_afternoon.pack(fill="x", pady=(4, 10))

        ttk.Label(self.doctor_card, text="Preferred Appointment Date", style="Body.TLabel").pack(anchor="w")
        self.e_date = ttk.Entry(self.doctor_card)
        self.e_date.insert(0, "YYYY-MM-DD")
        self.e_date.pack(fill="x", pady=(4, 8))

        ttk.Label(self.doctor_card, text="Choose one doctor from either shift.", style="Body.TLabel").pack(anchor="w")

    def _build_payment_section(self):
        ttk.Label(self.payment_card, text="Select a payment method:", style="Body.TLabel").pack(anchor="w")

        options = ttk.Frame(self.payment_card, style="Card.TFrame")
        options.pack(fill="x", pady=(6, 6))
        ttk.Radiobutton(options, text="Debit Card", value="debit", variable=self.payment_method, command=self.toggle_payment_inputs).pack(side="left")
        ttk.Radiobutton(options, text="Cash", value="cash", variable=self.payment_method, command=self.toggle_payment_inputs).pack(side="left", padx=(20, 0))

        self.card_form = ttk.Frame(self.payment_card, style="Card.TFrame")
        self.card_form.pack(fill="x", pady=(4, 0))
        self.card_form.columnconfigure(1, weight=1)

        ttk.Label(self.card_form, text="Name on Card", style="Body.TLabel").grid(row=0, column=0, sticky="w", pady=4)
        self.e_card_name = ttk.Entry(self.card_form)
        self.e_card_name.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=4)

        ttk.Label(self.card_form, text="Card Number", style="Body.TLabel").grid(row=1, column=0, sticky="w", pady=4)
        self.e_card_number = ttk.Entry(self.card_form)
        self.e_card_number.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=4)

        self.cash_note = ttk.Label(
            self.payment_card,
            text="Please proceed to the front desk to complete your cash payment.",
            style="Body.TLabel",
            wraplength=460,
            justify="left"
        )
        self.toggle_payment_inputs()

    def verify_age(self):
        age_text = self.e_age.get().strip()
        if not age_text.isdigit():
            self.age_message.config(text="Please enter a valid numeric age.", foreground="#b42318")
            return

        age = int(age_text)
        if age < 18:
            self.age_message.config(
                text="Patient is under 18. Please attend with a guardian.",
                foreground="#b42318"
            )
        else:
            self.age_message.config(text="Age verified successfully.", foreground="#166534")

    def check_symptoms(self):
        answers = [var.get().lower() for var in self.symptom_vars]

        if answers[0] == "yes" and answers[1] == "yes" and answers[2] == "yes":
            text = "Recommendation: Book a thyroid level check-up appointment."
        elif answers[3] == "yes" and answers[4] == "yes":
            text = "Recommendation: Book a mental health check-up focused on depression."
        elif answers[5] == "yes" and answers[6] == "yes" and answers[7] == "yes":
            text = "Recommendation: Book a diabetes screening appointment."
        else:
            text = "No specific issue detected from answers. A general physician consultation is still recommended."

        self.symptoms_result.config(text=text)
        self.status_text.set("Symptoms analyzed. You can continue to confirm appointment.")

    def toggle_payment_inputs(self):
        if self.payment_method.get() == "debit":
            self.cash_note.pack_forget()
            self.card_form.pack(fill="x", pady=(4, 0))
        else:
            self.card_form.pack_forget()
            self.cash_note.pack(anchor="w", pady=(8, 0))

    def confirm_appointment(self):
        name = self.e_name.get().strip()
        age = self.e_age.get().strip()
        patient_id = self.e_id.get().strip()
        phone = self.e_phone.get().strip()
        date = self.e_date.get().strip()

        if not name or not age or not patient_id or not phone or not date:
            messagebox.showwarning("Missing Information", "Please complete all required fields before confirmation.")
            return

        doctor = self.combo_morning.get() if self.combo_morning.get() else self.combo_afternoon.get()
        payment_text = "Debit Card" if self.payment_method.get() == "debit" else "Cash"

        summary = (
            f"Appointment Confirmed\n\n"
            f"Patient: {name}\n"
            f"Age: {age}\n"
            f"ID: {patient_id}\n"
            f"Phone: {phone}\n"
            f"Doctor: {doctor}\n"
            f"Date: {date}\n"
            f"Payment: {payment_text}\n\n"
            "A confirmation text message will be sent shortly."
        )
        messagebox.showinfo("Success", summary)
        self.status_text.set("Appointment confirmed successfully.")


if __name__ == "__main__":
    root = tk.Tk()
    app = AppointmentApp(root)
    root.mainloop()
