from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

# لون خلفية التطبيق (رمادي فاتح مثل الصورة)
Window.clearcolor = (0.88, 0.88, 0.88, 1)


class GermanTrainerApp(App):
    def build(self):
        self.questions = [
            ("1. How does 'W' sound in German?", "v"),
            ("2. How does 'Z' sound in German?", "ts"),
            ("3. What is 'Green' in German?", "grün"),
            ("4. What is 'Red' in German?", "rot"),
            ("5. What is number 14 in German?", "vierzehn"),
            ("6. What is number 17 in German?", "siebzehn"),
            ("7. What is 'I have' in German?", "ich habe"),
            ("8. How do you say 'Good morning'?", "guten morgen"),
            ("9. How do you say 'Thank you'?", "danke"),
            ("10. How do you say 'Excuse me'?", "entschuldigung"),
            ("11. What is 'Water' in German?", "wasser"),
            ("12. What is 'Bread' in German?", "brot"),
            ("13. What is 'I am' in German?", "ich bin"),
            ("14. 'Where is the train station?' -> Wo ist der ___?", "bahnhof"),
            ("15. Article (der/die/das) for 'Auto'?", "das"),
            ("16. Article (der/die/das) for 'Frau'?", "die"),
            ("17. Article (der/die/das) for 'Mann'?", "der"),
            ("18. How do you say 'Tomorrow' in German?", "morgen"),
            ("19. What is 'Monday' in German?", "montag"),
            ("20. How do you say 'See you soon'?", "bis bald")
        ]
        self.index = 0
        self.score = 0

        self.layout = BoxLayout(orientation='vertical', padding=30, spacing=15)

        # عداد النقاط
        self.score_label = Label(
            text=f"Score: 0 / {len(self.questions)}",
            font_size='20sp',
            bold=True,
            color=(0.15, 0.45, 0.75, 1),
            size_hint=(1, 0.1)
        )
        self.layout.add_widget(self.score_label)

        # نص السؤال
        self.question_label = Label(
            text=self.questions[0][0],
            font_size='22sp',
            bold=True,
            color=(0, 0, 0, 1),
            halign="center",
            size_hint=(1, 0.22)
        )
        self.question_label.bind(size=self.question_label.setter('text_size'))
        self.layout.add_widget(self.question_label)

        # مربع كتابة الإجابة
        self.answer_input = TextInput(
            hint_text="Type your answer here...",
            multiline=False,
            foreground_color=(0, 0, 0, 1),
            font_size='22sp',
            halign="center",
            size_hint=(0.85, 0.12),
            pos_hint={'center_x': 0.5}
        )
        self.layout.add_widget(self.answer_input)

        # رسالة النتيجة (صحيح / خطأ)
        self.feedback_label = Label(
            text="",
            font_size='18sp',
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.1)
        )
        self.layout.add_widget(self.feedback_label)

        # زر التحقق من الإجابة (أزرق ناصع)
        self.check_btn = Button(
            text="Check Answer",
            font_size='20sp',
            background_normal='',
            background_color=(0.11, 0.56, 0.90, 1),
            color=(1, 1, 1, 1),
            size_hint=(0.65, 0.12),
            pos_hint={'center_x': 0.5}
        )
        self.check_btn.bind(on_press=self.check_answer)
        self.layout.add_widget(self.check_btn)

        # زر السؤال التالي (أخضر ناصع)
        self.next_btn = Button(
            text="Next Question ->",
            font_size='20sp',
            background_normal='',
            background_color=(0.25, 0.63, 0.28, 1),
            color=(1, 1, 1, 1),
            size_hint=(0.65, 0.12),
            pos_hint={'center_x': 0.5}
        )
        self.next_btn.bind(on_press=self.next_question)
        self.layout.add_widget(self.next_btn)

        # زر إعادة المحاولة (مخفي حتى نهاية الاختبار)
        self.restart_btn = Button(
            text="Restart Quiz",
            font_size='20sp',
            background_normal='',
            background_color=(0.85, 0.35, 0.15, 1),
            color=(1, 1, 1, 1),
            size_hint=(0.65, 0.12),
            pos_hint={'center_x': 0.5},
            opacity=0,
            disabled=True
        )
        self.restart_btn.bind(on_press=self.restart_quiz)
        self.layout.add_widget(self.restart_btn)

        return self.layout

    def check_answer(self, instance):
        if self.index >= len(self.questions):
            return
        user_ans = self.answer_input.text.strip().lower()
        correct_ans = self.questions[self.index][1].lower()

        if user_ans == correct_ans:
            self.score += 1
            self.score_label.text = f"Score: {self.score} / {len(self.questions)}"
            self.feedback_label.text = "Richtig! (Correct)"
            self.feedback_label.color = (0.15, 0.60, 0.20, 1)
        else:
            self.feedback_label.text = f"Falsch! Answer: {correct_ans}"
            self.feedback_label.color = (0.85, 0.15, 0.15, 1)

        self.check_btn.disabled = True

    def next_question(self, instance):
        self.index += 1
        if self.index < len(self.questions):
            self.question_label.text = self.questions[self.index][0]
            self.answer_input.text = ""
            self.feedback_label.text = ""
            self.check_btn.disabled = False
        else:
            self.question_label.text = f"Quiz Finished!\nFinal Score: {self.score} / {len(self.questions)}"
            self.answer_input.disabled = True
            self.check_btn.disabled = True
            self.next_btn.disabled = True
            self.feedback_label.text = "Super gemacht!"
            self.feedback_label.color = (0.15, 0.45, 0.75, 1)
            self.restart_btn.opacity = 1
            self.restart_btn.disabled = False

    def restart_quiz(self, instance):
        self.index = 0
        self.score = 0
        self.score_label.text = f"Score: 0 / {len(self.questions)}"
        self.question_label.text = self.questions[0][0]
        self.answer_input.text = ""
        self.answer_input.disabled = False
        self.feedback_label.text = ""
        self.check_btn.disabled = False
        self.next_btn.disabled = False
        self.restart_btn.opacity = 0
        self.restart_btn.disabled = True


if __name__ == '__main__':
    GermanTrainerApp().run()
