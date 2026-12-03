import random
import time

class Batsman:
    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.balls = 0
        self.fours = 0
        self.sixes = 0
        self.is_out = False

    def face_ball(self, runs, is_wicket):
        self.balls += 1
        if is_wicket:
            self.is_out = True
        else:
            self.runs += runs
            if runs == 4:
                self.fours += 1
            elif runs == 6:
                self.sixes += 1

    @property
    def strike_rate(self):
        return (self.runs / self.balls * 100) 
        if self.balls > 0 else 0.0
class Innings:
    DELIVERY_OUTCOMES = [0, 1, 2, 3, 4, 6, "W"]
    OUTCOME_WEIGHTS = [0.32, 0.35, 0.10, 0.03, 0.12, 0.05, 0.03]

    def __init__(self, batting_team, max_overs=5, target=None):
        self.batting_team = batting_team
        self.max_overs = max_overs
        self.target = target
        self.total_runs = 0
        self.wickets = 0
        self.balls_bowled = 0
        self.lineup = [Batsman(f"{batting_team} Player {i+1}") for i in range(11)]
        self.striker_idx = 0
        self.non_striker_idx = 1
        self.next_bat_idx = 2

    def play_ball(self):
        outcome = random.choices(self.DELIVERY_OUTCOMES, weights=self.OUTCOME_WEIGHTS, k=1)[0]
        self.balls_bowled += 1
        striker = self.lineup[self.striker_idx]

        if outcome == "W":
            striker.face_ball(0, is_wicket=True)
            self.wickets += 1
            desc = f"WICKET! {striker.name} departs ({striker.runs} off {striker.balls}b)."
            if self.next_bat_idx < len(self.lineup):
                self.striker_idx = self.next_bat_idx
                self.next_bat_idx += 1
            return outcome, desc
        runs = int(outcome)
        striker.face_ball(runs, is_wicket=False)
        self.total_runs += runs
        desc = f"{runs} run(s)" if runs > 0 else "Dot ball"

        if runs % 2 == 1:
            self.striker_idx, self.non_striker_idx = self.non_striker_idx, self.striker_idx
        return runs, desc

    def start(self, interactive=True):
        total_balls = self.max_overs * 6
        print(f"\n{'=' * 50}\n--- {self.batting_team} INNINGS START ---")
        if self.target:
            print(f"Target to win: {self.target} runs in {self.max_overs} overs ({total_balls} balls)")
        print(f"{'=' * 50}")

        while self.balls_bowled < total_balls and self.wickets < 10:
            if interactive and self.balls_bowled % 6 == 0:
                input(f"\n[Over {(self.balls_bowled // 6) + 1}] Press Enter to bowl...")
            over_no = self.balls_bowled // 6
            ball_no = (self.balls_bowled % 6) + 1
            outcome, desc = self.play_ball()
            print(f"Over {over_no}.{ball_no} -> {desc} | Score: {self.total_runs}/{self.wickets}")
            if ball_no == 6:
                self.striker_idx, self.non_striker_idx = self.non_striker_idx, self.striker_idx
            if self.target and self.total_runs >= self.target:
                print(f"\nTarget achieved in {self.balls_bowled // 6}.{self.balls_bowled % 6} overs!")
                break
            time.sleep(0.05)
        self.display_scorecard()

    def display_scorecard(self):
        print(f"\n--- {self.batting_team} Scorecard ---")
        print(f"{'Batsman':<20} {'Runs':<6} {'Balls':<6} {'4s':<4} {'6s':<4} {'SR':<6}")
        print("-" * 50)
        for b in self.lineup:
            if b.balls > 0 or not b.is_out and b == self.lineup[self.striker_idx]:
                status = "out" if b.is_out else "not out*"
                print(f"{b.name + ' (' + status + ')':<20} {b.runs:<6} {b.balls:<6} {b.fours:<4} {b.sixes:<4} {b.strike_rate:<6.1f}")
        print("-" * 50)
        print(f"Total: {self.total_runs}/{self.wickets} in {self.balls_bowled // 6}.{self.balls_bowled % 6} overs\n")

def play_t20_match():
    team_a = "Mumbai Strikers"
    team_b = "Chennai Super Blasters"
    overs = 5
    print("=== THE ULTIMATE T20 CRICKET CLASH ===")
    toss_winner = random.choice([team_a, team_b])
    toss_decision = random.choice(["bat", "bowl"])
    print(f"Toss: {toss_winner} won the toss and elected to {toss_decision} first.\n")
    if (toss_winner == team_a and toss_decision == "bat") or (toss_winner == team_b and toss_decision == "bowl"):
        first_bat, second_bat = team_a, team_b
    else:
        first_bat, second_bat = team_b, team_a
    inn1 = Innings(batting_team=first_bat, max_overs=overs)
    inn1.start(interactive=False)
    target = inn1.total_runs + 1
    inn2 = Innings(batting_team=second_bat, max_overs=overs, target=target)
    inn2.start(interactive=False)
    print("=" * 50)
    if inn2.total_runs >= target:
        margin = 10 - inn2.wickets
        print(f"RESULT: {second_bat} won by {margin} wicket(s)!")
    elif inn2.total_runs == target - 1:
        print("RESULT: Match Tied! (Super Over needed)")
    else:
        margin = inn1.total_runs - inn2.total_runs
        print(f"RESULT: {first_bat} won by {margin} run(s)!")
    print("=" * 50)

if __name__ == "__main__":
    play_t20_match()