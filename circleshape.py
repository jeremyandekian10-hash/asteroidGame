import pygame


def circle_touches_segment(circle, point_a, point_b):
    segment = point_b - point_a

    circle_to_a = circle.position - point_a

    # Find the closest point on the segment
    t = circle_to_a.dot(segment) / segment.length_squared()

    # Keep t between 0 and 1 so it stays on the segment
    t = max(0, min(1, t))

    closest_point = point_a + segment * t

    distance = circle.position.distance_to(closest_point)

    return distance <= circle.radius


class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    def collides_with(self, other):

        # If the other object is a triangle (Player)
        if hasattr(other, "triangle"):

            point_a, point_b, point_c = other.triangle()

            # Check side AB
            if circle_touches_segment(self, point_a, point_b):
                return True

            # Check side BC
            if circle_touches_segment(self, point_b, point_c):
                return True

            # Check side CA
            if circle_touches_segment(self, point_c, point_a):
                return True

            return False

        # Otherwise use circle vs circle
        distance = self.position.distance_to(other.position)

        return distance <= self.radius + other.radius