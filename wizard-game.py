import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shield_active = False
        self.evade_active = False
        self.deflect_active = False  # whether deflect is active
        self.ability_uses = {}  # track remaining uses per ability
        self.ability_attempt_failed = False  # whether the last ability use attempt failed
        self.low_sweep_active = False  # whether low sweep is active
        self.can_attack = True  # whether this character can perform an attack this turn
        self.healing_sprout_active = False  # when True, next incoming attack heals instead of damages

    def register_ability(self, ability_name, uses=1):
        self.ability_uses[ability_name] = uses

    def can_use(self, ability_name):
        return self.ability_uses.get(ability_name, 0) > 0

    def use_ability(self, ability_name):
        if self.can_use(ability_name):
            self.ability_uses[ability_name] -= 1
            return True
        print(f"{self.name} cannot use {ability_name} again.")
        self.ability_attempt_failed = True
        return False

    def attack(self, opponent):
        damage = random.randint(self.attack_power - 10, self.attack_power + 10)
        if getattr(opponent, "healing_sprout_active", False):
            opponent.health += damage
            if opponent.health > opponent.max_health:
                opponent.health = opponent.max_health
            print(f"{self.name} attacks {opponent.name} for {damage} damage! But {opponent.name}'s Healing Sprout converts it into healing. {opponent.name} current health: {opponent.health}")
            opponent.healing_sprout_active = False
        else:
            opponent.health -= damage
            print(f"{self.name} attacks {opponent.name} for {damage} damage! {opponent.name} current health: {opponent.health}")
            if opponent.health <= 0:
                print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        heal_amount = random.randint(10, 20)
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} heals for {heal_amount} health! {self.name} current health: {self.health}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
        self.register_ability("shield_bash")
        self.register_ability("mighty_blow")

    def shield_bash(self, opponent):
        if not self.use_ability("shield_bash"):
            return
        damage = random.randint(20, 30)
        opponent.health -= damage
        print(f"{self.name} uses Shield Bash on {opponent.name} for {damage} damage!")

    def mighty_blow(self, opponent):
        if not self.use_ability("mighty_blow"):
            return
        damage = 50
        self.health -= 20
        opponent.health -= damage
        print(f"{self.name} uses Mighty Blow on {opponent.name} for {damage} damage!")
        print(f"{self.name} takes 20 damage in recoil! {self.name} current health: {self.health}")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
        self.register_ability("fireball")
        self.register_ability("deflect")

    def fireball(self, opponent):
        if not self.use_ability("fireball"):
            return
        damage = random.randint(30, 50)
        opponent.health -= damage
        print(f"{self.name} casts Fireball on {opponent.name} for {damage} damage!")

    def deflect(self, opponent, damage=None):
        if not self.use_ability("deflect"):
            return
        # if called as preparation (no damage) set flag, else reflect
        if damage is None:
            self.deflect_active = True
            print(f"{self.name} prepares to deflect the next attack!")
            return
        # reflect given damage
        print(f"{self.name} deflects the attack back to {opponent.name}!")
        opponent.health -= damage
        print(f"{opponent.name} takes {damage} damage! {opponent.name} current health: {opponent.health}")

# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)
        self.register_ability("quick_shot")
        self.register_ability("evade")

    def quick_shot(self, opponent):
        if not self.use_ability("quick_shot"):
            return
        print(f"{self.name} uses Quick Shot!")
        self.attack(opponent)
        self.attack(opponent)

    def evade(self):
        if not self.use_ability("evade"):
            return
        print(f"{self.name} uses Evade!")
        self.evade_active = True  

# Paladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=20)
        self.register_ability("holy_strike")
        self.register_ability("divine_shield")

    def holy_strike(self, opponent):
        if not self.use_ability("holy_strike"):
            return
        bonus_damage = 10
        opponent.health -= (self.attack_power + bonus_damage)
        print(f"{self.name} uses Holy Strike on {opponent.name}!")
        print(f"Deals {self.attack_power + bonus_damage} damage!")

    def divine_shield(self):
        if not self.use_ability("divine_shield"):
            return
        print(f"{self.name} uses Divine Shield!")
        self.shield_active = True
        self.heal()  

# Centaur class (inherits from Character)
class Centaur(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=25)
        self.register_ability("low_sweep")
        self.register_ability("nature_cure")

    def low_sweep(self, opponent):
        if not self.use_ability("low_sweep"):
            return
        self.low_sweep_active = True
        damage = random.randint(20, 35)
        opponent.health -= damage
        opponent.can_attack = False
        print(f"{self.name} performs a Low Sweep on {opponent.name} for {damage} damage!")
        print(f"{opponent.name} is unable to attack this turn!")
    
    def nature_cure(self):
        if not self.use_ability("nature_cure"):
            return
        self.health = self.max_health
        print(f"{self.name} uses Nature Cure and restores health to full!")

# Druid class (inherits from Character)
class Druid(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=25)
        self.register_ability("entangling_roots")
        self.register_ability("healing_sprout")

    def entangling_roots(self, opponent):
        if not self.use_ability("entangling_roots"):
            return
        damage = 40
        opponent.health -= damage
        print(f"{self.name} uses Entangling Roots on {opponent.name} for {damage} damage!")
        opponent.can_attack = False
        print(f"{opponent.name} current health: {opponent.health}")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def healing_sprout(self):
        if not self.use_ability("healing_sprout"):
            return
        print(f"{self.name} uses Healing Sprout!")
        self.health = min(self.health + 20, self.max_health)
        print(f"{self.name} heals for 20 health! {self.name} current health: {self.health}")
        self.healing_sprout_active = True
        print(f"{self.name}'s Healing Sprout will convert the next incoming attack into healing.")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def summon_minions(self):
        # Wizard occasionally summons minions which restores some health
        minion_health = random.randint(10, 20)
        self.health += minion_health
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} summons minions and restores {minion_health} health! {self.name} current health: {self.health}")

    def regenerate(self):
        self.health += 5
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 5 health! {self.name} current health: {self.health}")

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  
    print("5. Centaur")  
    print("6. Druid")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    elif class_choice == '5':
        return Centaur(name)
    elif class_choice == '6':
        return Druid(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            if isinstance(player, Warrior):
                print("1. Shield Bash")
                print("2. Mighty Blow")
            elif isinstance(player, Archer):
                print("1. Quick Shot")
                print("2. Evade")
            elif isinstance(player, Paladin):
                print("1. Holy Strike")
                print("2. Divine Shield")
            elif isinstance(player, Mage):
                print("1. Fireball")
                print("2. Deflect")
            elif isinstance(player, Centaur):
                print("1. Low Sweep")
                print("2. Nature Cure")
            elif isinstance(player, Druid):
                print("1. Entangling Roots")
                print("2. Healing Sprout")

            special_choice = input("Choose a special ability: ")

            if special_choice == '1':
                if isinstance(player, Archer):
                    player.quick_shot(wizard)
                elif isinstance(player, Warrior):
                    player.shield_bash(wizard)
                elif isinstance(player, Paladin):
                    player.holy_strike(wizard)
                elif isinstance(player, Mage):
                    player.fireball(wizard)
                elif isinstance(player, Centaur):
                    player.low_sweep(wizard)
                elif isinstance(player, Druid):
                    player.entangling_roots(wizard)

            elif special_choice == '2':
                if isinstance(player, Archer):
                    player.evade()
                elif isinstance(player, Warrior):
                    player.mighty_blow(wizard)
                elif isinstance(player, Paladin):
                    player.divine_shield()
                elif isinstance(player, Mage):
                    player.deflect_active = True
                    print(f"{player.name} prepares to deflect the next attack!")
                elif isinstance(player, Centaur):
                    player.nature_cure()
                elif isinstance(player, Druid):
                    player.healing_sprout()
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice. Try again.")

        if getattr(player, "ability_attempt_failed", False):
            player.ability_attempt_failed = False
            continue

        if wizard.health > 0:
            wizard.regenerate()
            # 20% chance for the Dark Wizard to summon minions and heal
            if random.random() < 0.20:
                if hasattr(wizard, 'summon_minions'):
                    wizard.summon_minions()
            # if the wizard was disabled from attacking (by entangling roots / low sweep), skip this attack
            if not getattr(wizard, "can_attack", True):
                print(f"{wizard.name} is unable to attack this turn!")
                # reset flag so wizard can attack in subsequent turns
                wizard.can_attack = True
            else:
                if getattr(player, "shield_active", False):
                    print(f"{player.name}'s Divine Shield blocks all incoming damage this turn!")
                    player.shield_active = False
                elif getattr(player, "evade_active", False):
                    print(f"{player.name} evades the attack!")
                    player.evade_active = False
                elif getattr(player, "deflect_active", False) and isinstance(player, Mage):
                    player.deflect(wizard, wizard.attack_power)
                    player.deflect_active = False
                elif getattr(player, "low_sweep_active", False):
                    player.low_sweep_active = False
                else:
                    wizard.attack(player)

if __name__ == "__main__":
    player = create_character()
    enemy = EvilWizard("Dark Wizard")
    battle(player, enemy)
