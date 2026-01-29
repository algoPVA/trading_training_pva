from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle
from kivy.clock import Clock
from kivy.uix.slider import Slider
import pandas as pd
from datetime import datetime, timedelta
from collections import deque
import random

class ChartWidget(Widget):
#     """Виджет для отрисовки свечного графика."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.candles = []  # Список свечей для отрисовки
        self.scale_y = 1.0
        self.offset_y = 0
        self.scale_x = 10
        self.candle_width = 10
        self.margin = 50
        self.colors = {
            'bull': (0.2, 0.8, 0.2, 1),   # Зеленый
            'bear': (0.8, 0.2, 0.2, 1),   # Красный
            'grid': (0.3, 0.3, 0.3, 0.5), # Сетка
            'text': (1, 1, 1, 1)          # Текст
        }

    def update_candles(self, candles):
        """Обновление данных свечей."""
        self.candles = candles[-50:]  # Показываем последние 50 свечей
        self._calculate_scale()
        self.draw()

    def _calculate_scale(self):
        """Расчет масштаба графика."""
        if not self.candles:
            return
        
        highs = [c['high'] for c in self.candles]
        lows = [c['low'] for c in self.candles]
        
        max_price = max(highs)
        min_price = min(lows)
        price_range = max_price - min_price
        
        if price_range > 0:
            self.scale_y = (self.height - 2 * self.margin) / price_range
            self.offset_y = min_price

    def draw(self):
        """Отрисовка графика."""
        self.canvas.clear()
        
        if not self.candles:
            return
        
        # Рисуем сетку
        with self.canvas:
            # Вертикальные линии
            for i in range(0, len(self.candles), 5):
                x = self.margin + i * (self.candle_width + 2)
                Color(*self.colors['grid'])
                Line(points=[x, self.margin, x, self.height - self.margin], width=0.5)
            
            # Горизонтальные линии (уровни цен)
            price_levels = 10
            for i in range(price_levels + 1):
                y = self.margin + (i / price_levels) * (self.height - 2 * self.margin)
                price = self.offset_y + (self.height - self.margin - y) / self.scale_y
                Color(*self.colors['grid'])
                Line(points=[self.margin, y, self.width - self.margin, y], width=0.5)
                
                # Подписи цен
                Color(*self.colors['text'])
                self._draw_text(f"{price:.2f}", 10, y - 10, font_size=12)

#         # Рисуем свечи
#         for i, candle in enumerate(self.candles):
#             x = self.margin + i * (self.candle_width + 2)
            
#             # Вычисляем координаты
#             y_high = self._price_to_y(candle['high'])
#             y_low = self._price_to_y(candle['low'])
#             y_open = self._price_to_y(candle['open'])
#             y_close = self._price_to_y(candle['close'])
            
#             # Определяем цвет свечи
#             is_bull = candle['close'] >= candle['open']
#             color = self.colors['bull'] if is_bull else self.colors['bear']
            
#             # Тень (wick)
#             with self.canvas:
#                 Color(*color)
#                 Line(points=[x + self.candle_width/2, y_high, 
#                             x + self.candle_width/2, y_low], width=1)
            
#             # Тело свечи (body)
#             body_top = max(y_open, y_close)
#             body_bottom = min(y_open, y_close)
#             body_height = max(2, abs(y_open - y_close))  # Минимальная высота
            
#             with self.canvas:
#                 Color(*color)
#                 Rectangle(pos=(x, body_bottom), 
#                          size=(self.candle_width, body_height))

    def _price_to_y(self, price):
        """Конвертирует цену в Y-координату."""
        return self.height - self.margin - (price - self.offset_y) * self.scale_y

#     def _draw_text(self, text, x, y, font_size=14):
#         """Вспомогательная функция для отрисовки текста."""
#         from kivy.core.text import Label as CoreLabel
#         label = CoreLabel(text=text, font_size=font_size)
#         label.refresh()
#         self.canvas.add(label.texture)
#         self.canvas.ask_update()