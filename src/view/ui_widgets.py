"""Reusable controls for the menu interface."""

import pygame

from src.view.ui_style import Colors, Fonts, Layout


class Button:
    """A clickable, rectangular menu button."""

    def __init__(
        self,
        text,
        rect,
        on_click=None,
        font_size=12,
        hover_enabled=True,
    ):
        self.text = text
        self.rect = pygame.Rect(rect)
        self.on_click = on_click
        self.font_size = font_size
        self.hover_enabled = hover_enabled
        self.hovered = False

    def contains(self, position):
        """Return whether a mouse position is inside this button."""
        return self.rect.collidepoint(position)

    def draw(self, screen):
        """Draw this button on the supplied Pygame screen."""
        self.hovered = (
            self.hover_enabled
            and self.contains(pygame.mouse.get_pos())
        )

        if self.hovered:
            background_color = Colors.BUTTON_BORDER
            border_color = Colors.BUTTON
        else:
            background_color = Colors.MIDNIGHT_BLUE
            border_color = Colors.BUTTON_BORDER

        pygame.draw.rect(screen, background_color, self.rect)
        pygame.draw.rect(
            screen,
            border_color,
            self.rect,
            Layout.BORDER_WIDTH,
        )

        font = Fonts.get(self.font_size)
        text_color = Colors.MIDNIGHT_BLUE if self.hovered else Colors.BODY_TEXT
        text_surface = font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        """Return True and run the action when this button is clicked."""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = (
                self.hover_enabled
                and self.contains(event.pos)
            )

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and self.contains(event.pos)
        ):
            if self.on_click is not None:
                self.on_click()
            return True

        return False


class Slider:
    """A horizontal slider."""

    def __init__(self, label, rect, value=0.5):
        
        self.label = label
        self.rect = pygame.Rect(rect)
        self.value = max(0.0, min(value, 1.0))
        self.dragging = False

    def draw(self, screen):
        """Draw the slider label, track, filled part, and handle."""
        
        label_font = Fonts.get(Layout.MENU_SLIDER_TEXT_SIZE)
        label_surface = label_font.render(
            self.label,
            True,
            Colors.BODY_TEXT,
        )
        screen.blit(
            label_surface,
            label_surface.get_rect(
                midright=(
                    self.rect.left - Layout.MENU_SLIDER_TEXT_GAP,
                    self.rect.centery,
                )
            ),
        )

        track = pygame.Rect(
            self.rect.left,
            self.rect.centery - 5,
            self.rect.width,
            10,
        )
        pygame.draw.rect(
            screen,
            Colors.MIDNIGHT_BLUE,
            track,
        )
        pygame.draw.rect(
            screen,
            Colors.BUTTON_BORDER,
            track,
            Layout.BORDER_WIDTH,
        )

        filled_rect = track.copy()
        filled_rect.width = round(track.width * self.value)
        pygame.draw.rect(screen, Colors.BUTTON, filled_rect)

        handle_x = track.left + round(track.width * self.value)
        handle = pygame.Rect(0, 0, 12, 24)
        handle.center = (handle_x, self.rect.centery)
        pygame.draw.rect(screen, Colors.GOLD_ACCENT, handle)
        pygame.draw.rect(
            screen,
            Colors.BODY_TEXT,
            handle,
            Layout.BORDER_WIDTH,
        )

    def handle_event(self, event):
        """Change the slider value when clicked or dragged."""
        
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and self.rect.collidepoint(event.pos)
        ):
            self.dragging = True

        if event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        if self.dragging and event.type in (
            pygame.MOUSEBUTTONDOWN,
            pygame.MOUSEMOTION,
        ):
            self.value = (event.pos[0] - self.rect.left) / self.rect.width
            self.value = max(0.0, min(self.value, 1.0))
            return True

        return False
