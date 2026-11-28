from pathlib import Path
import os
import sys
from tempfile import TemporaryDirectory
import unittest

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
os.environ.setdefault('PYGAME_HIDE_SUPPORT_PROMPT', '1')
CODE = Path(__file__).resolve().parents[1] / 'Code'
sys.path.insert(0, str(CODE))

import pygame
import main
from support import import_folder
from progress import load_progress


class Smoke(unittest.TestCase):
    def setUp(self):
        previous_directory = Path.cwd()
        os.chdir(CODE)
        self.addCleanup(os.chdir, previous_directory)
        pygame.init()
        self.addCleanup(pygame.quit)
        screen = pygame.display.set_mode((main.screen_width, main.screen_height))
        self.game = main.Game(screen)
        self.menu = main.menu(screen, self.game)

    def test_map_loads_and_level_draws(self):
        self.game.run()
        self.game.create_level(0)
        self.game.run()
        self.assertEqual(self.game.status, 'level')

    def test_menu_selection_matches_cursor_and_can_exit(self):
        self.menu.UP_KEY = True
        self.menu.main_menu.move_cursor()
        self.assertEqual(self.menu.main_menu.state, 'Creditos')
        self.assertEqual(self.menu.main_menu.cursor_rect.top, self.menu.main_menu.creditsy)
        self.menu.reset_keys()
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))
        self.menu.options.display_menu()
        self.assertIs(self.menu.curr_menu, self.menu.main_menu)
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        self.menu.main_menu.display_menu()
        self.assertFalse(self.menu.running)

    def test_health_handles_limits_and_zero_maximum(self):
        self.game.change_health(500)
        self.assertEqual(self.game.cur_health, 100)
        self.game.change_health(-500)
        self.assertEqual(self.game.cur_health, 0)
        self.game.ui.show_health(1, 0)
        self.game.ui.show_health(500, 100)

    def test_frames_load_in_numeric_order_and_ignore_metadata(self):
        with TemporaryDirectory() as directory:
            directory = Path(directory)
            for number in (10, 2, 1):
                surface = pygame.Surface((1, 1))
                surface.fill((number, 0, 0))
                pygame.image.save(surface, directory / f'frame{number}.png')
            (directory / 'notes.txt').write_text('not an image', encoding='utf-8')
            frames = import_folder(directory)
            self.assertEqual([frame.get_at((0, 0)).r for frame in frames], [1, 2, 10])

    def test_playable_campaign_path_unlocks_the_next_chapter_and_persists_it(self):
        with TemporaryDirectory() as directory:
            progress = Path(directory) / 'progress.json'
            game = main.Game(pygame.display.get_surface(), progress)
            self.assertEqual(game.max_level, 0)
            game.handle_key(pygame.K_RIGHT)
            self.assertEqual(game.overworld.current_level, 0)
            game.handle_key(pygame.K_SPACE)
            self.assertEqual(game.status, 'text')
            game.run()
            game.handle_key(pygame.K_RETURN)
            self.assertEqual(game.status, 'level')
            game.run()
            game.level.player.sprite.rect.center = game.level.goal.sprite.rect.center
            self.assertTrue(game.level.check_win())
            self.assertEqual(game.overworld.current_level, 1)
            self.assertEqual(load_progress(progress, 4), 1)
            resumed = main.Game(pygame.display.get_surface(), progress)
            self.assertEqual(resumed.overworld.current_level, 1)
            resumed.create_level(1)
            resumed.change_health(-100)
            resumed.check_game_over()
            self.assertEqual(resumed.cur_health, resumed.max_health)
            self.assertEqual(resumed.overworld.current_level, 1)
            self.assertEqual(resumed.max_level, 1)

    def test_story_cards_fit_and_all_five_levels_render(self):
        for chapter in main.levels:
            with self.subTest(chapter=chapter):
                self.game.create_text(chapter)
                story = self.game.text
                for line in story.lines:
                    self.assertLessEqual(story.font.size(line)[0], 660)
                self.assertLess(190 + len(story.lines) * 38, main.screen_height - 115)
                self.game.run()
                self.game.create_level(chapter)
                self.game.run()
                self.assertIsNotNone(self.game.level.goal.sprite)

    def test_malformed_progress_is_not_a_startup_error(self):
        with TemporaryDirectory() as directory:
            progress = Path(directory) / 'progress.json'
            for invalid in ('{invalid', '{"highest_unlocked": true}', '{"highest_unlocked": 9}'):
                progress.write_text(invalid, encoding='utf-8')
                self.assertEqual(load_progress(progress, 4), 0)
