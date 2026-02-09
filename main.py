class InvestigationManager:
    """
    Manages the investigation logic and determines which ending the player receives
    based on evidence collected and encounters during the murder mystery adventure.
    """
    
    def __init__(self):
        """Initialize the investigation state."""
        import random
        
        # List to track evidence items collected by the player
        self.collected_evidence = []
        
        # Track whether the player has encountered the killer
        self.has_encountered_killer = False
        
        # Track if the player has visited the basement
        self.has_visited_basement = False
        
        # Define possible killers and their unique evidence locations
        self.possible_killers = [
            "The Caretaker",
            "The Governor's Secretary",
            "The Family Physician"
        ]
        
        # Map each killer to their unique hiding location for final evidence
        self.killer_evidence_locations = {
            "The Caretaker": {
                "location": "the basement behind a loose brick",
                "evidence": "Caretaker's Gloves",
                "description": "A pair of stained leather gloves stuffed behind a loose brick in the basement wall."
            },
            "The Governor's Secretary": {
                "location": "the study desk's hidden compartment",
                "evidence": "Secretary's Correspondence",
                "description": "Incriminating letters hidden in a secret drawer within the study desk."
            },
            "The Family Physician": {
                "location": "the medical chamber under the floorboards",
                "evidence": "Physician's Medical Records",
                "description": "Falsified medical records concealed beneath the floorboards of the medical chamber."
            }
        }
        
        # Randomize the killer at the start of the game
        self.current_killer = random.choice(self.possible_killers)
        
        # All required evidence for the true ending (dynamically includes killer-specific evidence)
        self.all_required_evidence = [
            "The Basement Key",
            "Victim's Diary",
            "Poison Bottle",
            self.killer_evidence_locations[self.current_killer]["evidence"]
        ]
        
        # Dictionary storing gritty clue descriptions
        self.clue_descriptions = {
            "The Rusty Knife": [
                # Variation 1: Focus on physical details and dark atmosphere
                """You discover it half-buried beneath loose floorboards in the master bedroom.
The blade is a mottled brown-red, crusted with dried blood so old it's turned almost black.
The handle is fashioned from pale bone—human bone, perhaps—carved with strange geometric patterns
that catch the dim light in unsettling ways. Whoever wielded this blade knew exactly what they were doing.""",
                
                # Variation 2: Visceral and immediate
                """A rusted knife glints from the shadows beneath the writing desk. The blade is still 
stained with evidence of its terrible purpose—dark, crusty deposits that flake away at your touch.
The handle tells a story: bone, yellowed with age, etched with deliberate marks. Each groove seems
deliberate, ritualistic. This wasn't a crime of passion. This was calculated.""",
                
                # Variation 3: Investigative and atmospheric
                """The knife lies on the floor, partially concealed by the rug. Oxidized blood clings
to the steel blade in a grotesque patina. But it's the handle that arrests your attention—carved
from bone with meticulous precision, featuring intricate symbols that seem to mock any attempt at
understanding. This is the work of someone who takes pride in murder."""
            ],
            "The Victim's Letter": [
                # Variation 1: Desperate and betrayed
                """You find the letter crumpled beneath the victim's pillow, the ink smudged by what
might be tears or blood. The handwriting is frantic, uneven—written in fear and haste. The words
scream betrayal: 'I never thought YOU would do this. We were supposed to be friends. By the time
you read this, I may already be gone. Trust no one from the household. The person I trusted most
has become my executioner.' The letter is unsigned, but the despair is unmistakable.""",
                
                # Variation 2: Raw and chilling
                """Scrawled on yellowed parchment, the letter trembles with the hand that wrote it.
'I know what you've done. I know about the poison. I thought better of you—I trusted you with
my life, and you repaid that trust with murder.' The signature is torn away, but there's a name
scratched out repeatedly, as if the victim couldn't bear to write it. The final line reads: 'If
you're reading this, I'm already dead. Forgive me.'""",
                
                # Variation 3: Haunting legacy
                """The letter is stained and fragile, preserved in the victim's nightstand. The
handwriting deteriorates as it progresses, reflecting the writer's deteriorating state of mind.
'I realize now that the person I loved most in this house is planning my death. It pains me to
write this. It pains me more to accept it. But the evidence is undeniable. Tonight, I will either
escape this manor or be added to its long list of dark secrets. May God forgive them for what
they're about to do.'"""
            ],
            "The Bad Ending": [
                # Variation 1: Sensory horror
                """In your final moments, as you race toward the manor's exit, you hear it—a breath.
Not the wind. Not the house settling. A breath. Close. Too close. Your heart explodes in your chest
as you realize someone has been following you through the darkness, matching your pace, waiting.
You spin around but see nothing—only the black void. That's when you feel the blade. Cold. Piercing.
The breath becomes a whisper: 'You should never have come here.' The world goes dark.""",
                
                # Variation 2: Dawning realization
                """The hallway stretches before you, freedom so close you can almost taste it. But
in the suffocating silence, you become aware of a presence. Breathing. Someone breathing in the
darkness behind you. Your skin crawls. Every instinct screams at you to run, but your legs won't obey.
You turn slowly—too slowly—and feel rather than see the figure looming in the shadows. The last thing
you hear is a cruel laugh before pain consumes everything. You have become the manor's newest victim.""",
                
                # Variation 3: Trapped
                """As your hand reaches for the door handle, you freeze. There's a sound—barely
perceptible—of someone breathing in the darkness mere inches away. The realization hits like ice
water: you were never hunting the killer. You were being hunted. A gloved hand shoots toward your
throat. You try to scream, but only blood comes. In your final moment of consciousness, you understand
the terrible truth: the danger was always behind you, all along. Now it's inside you."""
            ]
        }
    
    def add_evidence(self, evidence_item):
        """
        Add a piece of evidence to the collected items.
        
        Args:
            evidence_item (str): The name of the evidence to collect
        """
        if evidence_item not in self.collected_evidence:
            self.collected_evidence.append(evidence_item)
            print(f"Evidence collected: {evidence_item}")
        else:
            print(f"{evidence_item} is already in your possession.")
    
    def mark_killer_encountered(self):
        """Mark that the player has encountered the killer."""
        self.has_encountered_killer = True
        print(f"\n*** You have encountered {self.current_killer}! ***\n")
    
    def mark_basement_visited(self):
        """Mark that the player has visited the basement."""
        self.has_visited_basement = True
    
    def discover_clue(self, clue_name, variation=None):
        """
        Display a gritty, atmospheric description when the player discovers a clue.
        
        Args:
            clue_name (str): The name of the clue being discovered
            variation (int): Optional - specific variation (0, 1, or 2). If None, random.
        
        Returns:
            str: The clue description
        """
        import random
        
        if clue_name not in self.clue_descriptions:
            return f"You find {clue_name}, but its significance eludes you."
        
        descriptions = self.clue_descriptions[clue_name]
        
        # Use specified variation or pick randomly
        if variation is None:
            selected_description = random.choice(descriptions)
        else:
            selected_description = descriptions[variation % len(descriptions)]
        
        # Display the clue with visual formatting
        print("\n" + "="*70)
        print(f"[CLUE DISCOVERED: {clue_name.upper()}]")
        print("="*70)
        print(selected_description)
        print("="*70 + "\n")
        
        return selected_description
    
    def trigger_final_scene(self):
        """
        Trigger the final scene when the player attempts to leave the manor.
        
        The ending is determined by the following logic:
        - BAD ENDING: Fewer than 2 evidence items collected
        - NEUTRAL ENDING: 2+ evidence items, but missing 'The Basement Key'
        - TRUE ENDING: All required evidence collected AND basement visited
        
        Returns:
            str: The ending type ('bad', 'neutral', or 'true')
        """
        
        evidence_count = len(self.collected_evidence)
        has_basement_key = "The Basement Key" in self.collected_evidence
        has_all_evidence = all(item in self.collected_evidence for item in self.all_required_evidence)
        
        # ===== BAD ENDING =====
        # Player failed to gather enough evidence
        if evidence_count < 2:
            self._trigger_bad_ending()
            return 'bad'
        
        # ===== NEUTRAL ENDING =====
        # Player has some evidence but lacks the critical basement key
        elif evidence_count >= 2 and not has_basement_key:
            self._trigger_neutral_ending()
            return 'neutral'
        
        # ===== TRUE ENDING =====
        # Player has ALL evidence and visited the crime scene (basement)
        elif has_all_evidence and self.has_visited_basement:
            self._trigger_true_ending()
            return 'true'
        
        # Fallback to neutral ending if conditions don't match perfectly
        else:
            self._trigger_neutral_ending()
            return 'neutral'
    
    def _trigger_bad_ending(self):
        """
        BAD ENDING: Player is ambushed and killed by the killer.
        Insufficient evidence prevented them from being prepared.
        """
        print("\n" + "="*60)
        print(f"BAD ENDING - {self.current_killer.upper()} STRIKES")
        print("="*60)
        print("\nWith insufficient evidence gathered, you wander the manor halls,")
        print("unaware of the danger lurking in the shadows.")
        print("\nAs you head toward the main exit, a figure emerges from the darkness...")
        print(f"It's {self.current_killer}! You realize too late that you've made a grave mistake.")
        print("\nWithout proper evidence to confront them, you are no match for their fury.")
        print("The manor has claimed another victim...")
        print("\n[GAME OVER - BAD ENDING]")
        print("="*60)
    
    def _trigger_neutral_ending(self):
        """
        NEUTRAL ENDING: Player escapes the manor but the killer remains unpunished.
        Missing critical evidence prevented a full investigation.
        """
        print("\n" + "="*60)
        print("NEUTRAL ENDING - ESCAPE WITHOUT JUSTICE")
        print("="*60)
        print("\nYou manage to gather some evidence during your investigation,")
        print("but critical pieces elude you.")
        print("\nWith incomplete evidence, you decide it's too risky to confront anyone.")
        print("You flee the manor and reach safety, contacting the authorities.")
        print(f"\nHowever, without all the evidence, {self.current_killer} skillfully covers")
        print("their tracks and escapes justice. The killer walks free...")
        print("\n[GAME OVER - NEUTRAL ENDING]")
        print("The mystery remains unsolved.")
        print("="*60)
    
    def _trigger_true_ending(self):
        """
        TRUE ENDING: Player confronts the killer with irrefutable evidence.
        The murder is solved and justice is served.
        """
        print("\n" + "="*60)
        print("TRUE ENDING - JUSTICE SERVED")
        print("="*60)
        print("\nArmed with all the evidence you've painstakingly gathered,")
        print(f"you confront {self.current_killer} in the manor hall.")
        print("\nYou present each piece of evidence:")
        for evidence in self.all_required_evidence:
            print(f"  • {evidence}")
        print(f"\nFaced with irrefutable proof of their crimes, {self.current_killer} confesses.")
        print("The police arrive and apprehend them. The mystery is finally solved!")
        print("\nJustice has been served. The manor is at peace once more.")
        print("\n[GAME OVER - TRUE ENDING]")
        print("="*60)
    
    def display_investigation_status(self):
        """Display the current investigation status to the player."""
        print("\n--- INVESTIGATION STATUS ---")
        print(f"Evidence collected: {len(self.collected_evidence)}/{len(self.all_required_evidence)}")
        if self.collected_evidence:
            print("Collected evidence:")
            for item in self.collected_evidence:
                print(f"  ✓ {item}")
        else:
            print("  (No evidence collected yet)")
        print(f"Basement visited: {'Yes' if self.has_visited_basement else 'No'}")
        print(f"Killer encountered: {'Yes' if self.has_encountered_killer else 'No'}")
        print("----------------------------\n")
    
    def display_killer_info(self):
        """Display information about the current killer and their evidence location."""
        print("\n" + "="*70)
        print("KILLER PROFILE")
        print("="*70)
        print(f"Suspect: {self.current_killer}")
        
        killer_info = self.killer_evidence_locations[self.current_killer]
        print(f"Final Evidence: {killer_info['evidence']}")
        print(f"Location: {killer_info['location']}")
        print(f"Details: {killer_info['description']}")
        print("="*70 + "\n")


class MysteryGame:
    """Interactive murder mystery game that allows players to explore and investigate."""
    
    def __init__(self):
        """Initialize the game."""
        self.investigation = InvestigationManager()
        self.current_location = "entrance_hall"
        self.game_over = False
        self.ending = None
        
        # Map of game locations and their descriptions
        self.locations = {
            "entrance_hall": {
                "name": "Entrance Hall",
                "description": "You stand in the grand entrance hall of the manor. Paintings of long-dead governors stare down at you menacingly."
            },
            "master_bedroom": {
                "name": "Master Bedroom",
                "description": "The master bedroom is ornate but disheveled. The victim was found here, sprawled across the bed."
            },
            "study": {
                "name": "Study",
                "description": "Books line the shelves. A large mahogany desk dominates the room. Papers are scattered about."
            },
            "medical_chamber": {
                "name": "Medical Chamber",
                "description": "A cold, clinical room filled with medical instruments and bottles of various remedies."
            },
            "basement": {
                "name": "Basement",
                "description": "The basement is dark and damp. Shadows dance in the corners. Something doesn't feel right down here."
            },
            "kitchen": {
                "name": "Kitchen",
                "description": "A well-stocked kitchen with a large stone fireplace. The scent of herbs and spices lingers in the air."
            }
        }
        
        # Evidence locations
        self.evidence_locations = {
            "master_bedroom": [
                {"item": "Victim's Diary", "found": False},
                {"item": "The Rusty Knife", "found": False}
            ],
            "study": [
                {"item": "Poison Bottle", "found": False}
            ],
            "kitchen": [
                {"item": "The Basement Key", "found": False}
            ],
            "basement": [
                {
                    "item": self.investigation.killer_evidence_locations[self.investigation.current_killer]["evidence"],
                    "found": False,
                    "requires_key": True
                } if self.investigation.current_killer == "The Caretaker" else {"item": None}
            ],
            "study": [
                {"item": "Secretary's Correspondence", "found": False} if self.investigation.current_killer == "The Governor's Secretary" else {"item": None},
                {"item": "Poison Bottle", "found": False}
            ],
            "medical_chamber": [
                {"item": "Physician's Medical Records", "found": False} if self.investigation.current_killer == "The Family Physician" else {"item": None}
            ]
        }
    
    def display_title(self):
        """Display the game title and welcome message."""
        print("\n" + "="*70)
        print("MURDER AT BLACKWOOD MANOR")
        print("="*70)
        print("\nA murder has occurred in Blackwood Manor.")
        print("The victim lies cold. The killer walks free among the staff.")
        print("\nYour mission: Gather evidence and unmask the murderer.")
        print("\nType 'help' at any time for commands.\n")
    
    def display_location(self):
        """Display current location information."""
        location = self.locations[self.current_location]
        print("\n" + "="*70)
        print(f"[{location['name'].upper()}]")
        print("="*70)
        print(f"\n{location['description']}\n")
        self._show_location_options()
    
    def _show_location_options(self):
        """Show available actions in current location."""
        if self.current_location == "entrance_hall":
            print("Available directions: [study] [master_bedroom] [kitchen] [basement] [medical_chamber]")
        elif self.current_location == "master_bedroom":
            print("You can: [search] for evidence, [look] around carefully")
            print("Or travel to: [entrance_hall]")
        elif self.current_location == "study":
            print("You can: [search] for evidence, [examine] the desk")
            if self.investigation.current_killer == "The Governor's Secretary":
                print("         [confront] The Governor's Secretary if you suspect them")
            else:
                print("         [suspect] The Governor's Secretary")
            print("Or travel to: [entrance_hall]")
        elif self.current_location == "kitchen":
            print("You can: [search] for evidence, [examine] the kitchen")
            print("Or travel to: [entrance_hall] [basement]")
        elif self.current_location == "basement":
            if not self.investigation.has_visited_basement:
                self.investigation.mark_basement_visited()
                print("\n*** You've discovered a new location - the BASEMENT! ***")
            print("You can: [search] for evidence, [examine] the walls")
            print("Or travel to: [kitchen] [entrance_hall]")
        elif self.current_location == "medical_chamber":
            print("You can: [search] for evidence, [examine] the medical records")
            if self.investigation.current_killer == "The Family Physician":
                print("         [confront] The Family Physician if you suspect them")
            print("Or travel to: [entrance_hall]")
    
    def search_location(self):
        """Search current location for evidence."""
        location_evidence = self.evidence_locations.get(self.current_location, [])
        
        if not location_evidence or all(e["found"] for e in location_evidence if e["item"]):
            print("\n[Search] There's nothing new to find here.")
            return
        
        print("\n[Search] You investigate the area carefully...\n")
        
        for evidence in location_evidence:
            if evidence["item"] and not evidence["found"]:
                # Check if this requires the basement key
                requires_key = evidence.get("requires_key", False)
                if requires_key and "The Basement Key" not in self.investigation.collected_evidence:
                    print("[Search] You notice a loose brick in the wall, but you need something to pry it open...")
                    continue
                
                evidence["found"] = True
                self.investigation.add_evidence(evidence["item"])
                self.investigation.discover_clue(evidence["item"])
                break
    
    def check_exit(self):
        """Check if player can exit the manor."""
        evidence_count = len(self.investigation.collected_evidence)
        
        if evidence_count == 0:
            print("\n[Exit] You cannot leave without investigating further!")
            return
        
        print("\n[Exit] You head toward the manor exit...\n")
        self.ending = self.investigation.trigger_final_scene()
        self.game_over = True
    
    def show_help(self):
        """Display help information."""
        print("\n" + "="*70)
        print("COMMANDS")
        print("="*70)
        print("[search]      - Search the current location for evidence")
        print("[look]        - Examine your surroundings more carefully")
        print("[status]      - Check your investigation progress")
        print("[suspect]     - View suspect information")
        print("[exit]        - Attempt to leave the manor")
        print("[help]        - Display this help message")
        print("\nLocation commands: [study] [master_bedroom] [kitchen] [basement] [medical_chamber]")
        print("="*70 + "\n")
    
    def display_status(self):
        """Show investigation status."""
        self.investigation.display_investigation_status()
    
    def display_suspect(self):
        """Show suspect information."""
        self.investigation.display_killer_info()
    
    def process_command(self, command):
        """Process player input."""
        command = command.lower().strip()
        
        if command in ["study", "master_bedroom", "kitchen", "basement", "medical_chamber", "entrance_hall"]:
            self.current_location = command
            self.display_location()
        elif command == "search":
            self.search_location()
        elif command == "look":
            print("\n[Look] You examine the area more carefully...")
            self.display_location()
        elif command == "status":
            self.display_status()
        elif command == "suspect":
            self.display_suspect()
        elif command == "exit":
            self.check_exit()
        elif command == "help":
            self.show_help()
        elif command == "quit":
            print("\n[Quit] You abandon your investigation and leave the manor.")
            self.game_over = True
        else:
            print(f"\n[?] Unknown command: '{command}'. Type 'help' for commands.")
    
    def run(self):
        """Main game loop."""
        self.display_title()
        self.investigation.display_killer_info()
        self.display_location()
        
        while not self.game_over:
            try:
                user_input = input("\n> Enter command: ").strip()
                if user_input:
                    self.process_command(user_input)
            except KeyboardInterrupt:
                print("\n\n[Interrupted] You abandon your investigation.")
                self.game_over = True
            except EOFError:
                print("\n[End of input] Game ended.")
                self.game_over = True
        
        print("\n" + "="*70)
        print("GAME ENDED")
        print("="*70)
        print("Thanks for playing Murder at Blackwood Manor!")
        print("Run the game again to face a new case with a different killer.\n")


# Main game entry point
if __name__ == "__main__":
    game = MysteryGame()
    game.run()


