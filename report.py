# Task 4 — Association (USES-A)
# Report does NOT inherit from anything — it holds references and uses them.
class Report:
    def __init__(self, analyser, saver):
        self.analyser = analyser   # USES-A DataAnalyser
        self.saver = saver         # USES-A ResultSaver

    def generate(self):
        print("Generating report...")
        self.analyser.analyse()
        self.analyser.print_results()
        # keep saver's data in sync with the analyser's latest result
        self.saver.result = self.analyser.result
        self.saver.save_json()
        print("Report complete.")