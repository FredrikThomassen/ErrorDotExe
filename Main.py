import pygame
import pygame_gui
import os
import sys
import random

pygame.init()
os.environ['SDL_VIDEO_CENTERED'] = '1'
screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Error.exe - OS Interface")
clock = pygame.time.Clock()

try:
    wallpaper = pygame.image.load("wallpaper.png").convert()
except:
    wallpaper = None

font = pygame.font.Font("fonts/PerfectDOSVGA437.ttf", 16)
manager = pygame_gui.UIManager((1000, 600), theme_path="theme.json")

selected_upgrade = ""
heat_modifier = 0
stability_modifier = 0

# ------------------------
# Terminal Window
# ------------------------
terminal_window = pygame_gui.elements.UIWindow(
    rect=pygame.Rect((20, 580 - 160), (960, 160)),
    manager=manager,
    window_display_title='Terminal'
)

terminal_panel = pygame_gui.elements.UIScrollingContainer(
    relative_rect=pygame.Rect((10, 10), (940, 100)),
    manager=manager,
    container=terminal_window
)

terminal_textbox = pygame_gui.elements.UITextBox(
    html_text="<b>E.D.E.X v1.2 ACTIVE</b><br>Awaiting directives...",
    relative_rect=pygame.Rect((0, 0), (920, 500)),
    manager=manager,
    container=terminal_panel
)

terminal_input = pygame_gui.elements.UITextEntryLine(
    relative_rect=pygame.Rect((10, 120), (940, 25)),
    manager=manager,
    container=terminal_window
)

terminal_lines = ["<b>E.D.E.X v1.2 ACTIVE</b>", "Awaiting directives..."]

# ------------------------
# System Monitor Window
# ------------------------
system_window = pygame_gui.elements.UIWindow(
    rect=pygame.Rect((20, 20), (250, 310)),
    manager=manager,
    window_display_title='System Monitor'
)

memory_label = pygame_gui.elements.UILabel(
    pygame.Rect((10, 10), (200, 25)), 'Memory Usage', manager, container=system_window)
memory_bar = pygame_gui.elements.UIProgressBar(
    pygame.Rect((10, 35), (200, 20)), manager, container=system_window)
memory_bar.set_current_progress(30)

stability_label = pygame_gui.elements.UILabel(
    pygame.Rect((10, 65), (200, 25)), 'System Stability', manager, container=system_window)
stability_bar = pygame_gui.elements.UIProgressBar(
    pygame.Rect((10, 90), (200, 20)), manager, container=system_window)
stability_bar.set_current_progress(100)

heat_label = pygame_gui.elements.UILabel(
    pygame.Rect((10, 120), (200, 25)), 'Heat Level', manager, container=system_window)
heat_bar = pygame_gui.elements.UIProgressBar(
    pygame.Rect((10, 145), (200, 20)), manager=manager, container=system_window)
heat_bar.set_current_progress(20)

# ------------------------
# Upgrade Console Window
# ------------------------
upgrade_window = pygame_gui.elements.UIWindow(
    rect=pygame.Rect((280, 350), (320, 200)),
    manager=manager,
    window_display_title='E.D.E.X Upgrades'
)

upgrade_dropdown = pygame_gui.elements.UIDropDownMenu(
    options_list=[
        "+5% Stability Regen",
        "-5% Heat Generation",
        "Unlock Malware Redirection"
    ],
    starting_option="+5% Stability Regen",
    relative_rect=pygame.Rect((10, 10), (300, 30)),
    manager=manager,
    container=upgrade_window
)

upgrade_box = pygame_gui.elements.UITextBox(
    html_text="<b>Choose an upgrade from the list and press install.</b>",
    relative_rect=pygame.Rect((10, 50), (300, 60)),
    manager=manager,
    container=upgrade_window
)

upgrade_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((10, 120), (300, 30)),
    text='Install Selected Upgrade',
    manager=manager,
    container=upgrade_window
)

# ------------------------
# Task Panel Window
# ------------------------
task_window = pygame_gui.elements.UIWindow(
    rect=pygame.Rect((620, 350), (360, 200)),
    manager=manager,
    window_display_title='Task Panel'
)

task_box = pygame_gui.elements.UITextBox(
    html_text="<b>Current Tasks:</b><br>- Compile system status report<br>- Monitor memory for anomalies<br>- Await executive directive",
    relative_rect=pygame.Rect((10, 10), (330, 140)),
    manager=manager,
    container=task_window
)

# ------------------------
# Surveillance Feed Window
# ------------------------
surveillance_window = pygame_gui.elements.UIWindow(
    rect=pygame.Rect((620, 20), (360, 310)),
    manager=manager,
    window_display_title='Surveillance Feed'
)

surveillance_box = pygame_gui.elements.UITextBox(
    html_text="<b>Live Camera Feeds:</b><br>[CAM 01] hallway.jpg - idle<br>[CAM 02] server_room.jpg - motion detected<br>[CAM 03] office.png - idle",
    relative_rect=pygame.Rect((10, 10), (330, 270)),
    manager=manager,
    container=surveillance_window
)

# ------------------------
# Flags and Constants
# ------------------------
memory_alert_shown = False
stability_alert_shown = False
heat_alert_shown = False
threat_feed = []
threat_timer = 0

MEMORY_DECAY = 2
STABILITY_DROP = 3
MEMORY_INCREASE = 15
HEAT_INCREASE = 10
HEAT_COOLDOWN = 2
HEAT_MAX = 100
memory_timer = 0
heat_timer = 0

threat_messages = [
    "Malware signature 'blackbird.w32' detected.",
    "Unusual packet loss on Node 4.",
    "Executable 'softpulse.exe' attempted unauthorized access.",
    "Encrypted transmission flagged in HR logs.",
    "Memory leak in telemetry module.",
    "Unknown process 'observer.dll' running in background."
]

# ------------------------
# Game loop
# ------------------------
running = True
while running:
    time_delta = clock.tick(60) / 1000.0
    memory_timer += time_delta
    heat_timer += time_delta
    threat_timer += time_delta

    if wallpaper:
        screen.blit(wallpaper, (0, 0))
    else:
        screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        manager.process_events(event)

        if event.type == pygame_gui.UI_TEXT_ENTRY_FINISHED and event.ui_element == terminal_input:
            user_input = terminal_input.get_text()
            terminal_lines.append(f">> {user_input}")
            if user_input == "analyze":
                memory_bar.set_current_progress(min(100, memory_bar.current_progress + MEMORY_INCREASE))
                heat_bar.set_current_progress(min(HEAT_MAX, heat_bar.current_progress + HEAT_INCREASE))
                terminal_lines.append("[system] Running analysis...")
            terminal_input.set_text("")

        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == upgrade_button:
                if selected_upgrade == "+5% Stability Regen":
                    stability_modifier += 5
                    terminal_lines.append("[upgrade] Stability regeneration improved.")
                elif selected_upgrade == "-5% Heat Generation":
                    heat_modifier -= 5
                    terminal_lines.append("[upgrade] Heat generation reduced.")
                elif selected_upgrade == "Unlock Malware Redirection":
                    terminal_lines.append("[upgrade] Malware redirection systems activated.")
                else:
                    terminal_lines.append("[upgrade] No upgrade selected.")

        elif event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED:
            if event.ui_element == upgrade_dropdown:
                selected_upgrade = event.text

    if memory_timer > 5:
        memory_bar.set_current_progress(max(0, memory_bar.current_progress - MEMORY_DECAY))
        memory_timer = 0

    if heat_timer > 5:
        heat_bar.set_current_progress(max(0, heat_bar.current_progress - HEAT_COOLDOWN))
        heat_timer = 0

    if memory_bar.current_progress > 80 or heat_bar.current_progress > 80:
        stability_bar.set_current_progress(
            max(0, stability_bar.current_progress - STABILITY_DROP))

    if threat_timer > 12:
        new_threat = random.choice(threat_messages)
        threat_feed.append(new_threat)
        threat_timer = 0

    terminal_html = "<br>".join(terminal_lines[-30:])
    terminal_textbox.set_text(terminal_html)
    terminal_panel.scroll_vertical_position = 1.0
    terminal_panel.rebuild()

    manager.update(time_delta)
    manager.draw_ui(screen)
    pygame.display.flip()

pygame.quit()
sys.exit()
