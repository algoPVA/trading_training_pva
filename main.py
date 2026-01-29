from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle
from kivy.clock import Clock
from kivy.uix.slider import Slider
import pandas as pd
from datetime import datetime, timedelta, date
from collections import deque
import random
from custom_widgets.chart_widget import ChartWidget
from utils.api_moex_loader import ApiMoexLoader
from utils.dclasses import Settings

# class DataSimulator:
#     """Загружает и симулирует поток данных."""
#     def __init__(self, ticker="AAPL", start_date="2024-01-01"):
#         self.ticker = ticker
#         self.start_date = start_date
#         self.minute_data = None
#         self.current_idx = 0  # Текущий индекс в массиве минутных данных
#         self.current_1min_candle = None
#         self.current_5min_candles = deque(maxlen=100)  # Храним последние 100 свечей
#         self._load_initial_data()

#     def _load_initial_data(self):
#         """Загрузка исторических минутных данных (симуляция API)."""
#         end_date = (datetime.today() + timedelta(days=1)).strftime('%Y-%m-%d')
#         # Загружаем дневные данные и пересэмплируем в минутные для примера
#         data = yf.download(self.ticker, start=self.start_date, end=end_date, interval='1d')
#         if data.empty:
#             # Если данных нет, создаем синтетические
#             dates = pd.date_range(start=self.start_date, periods=1000, freq='T')
#             data = pd.DataFrame(index=dates)
#             data['Close'] = 100 + (pd.np.cumsum(pd.np.random.randn(1000)) * 0.5)
#         else:
#             # Пересэмплирование дневных данных в минутные (для демо)
#             data = data.resample('T').ffill()
        
#         data['Open'] = data['Close'].shift(1)
#         data['High'] = data[['Open', 'Close']].max(axis=1)
#         data['Low'] = data[['Open', 'Close']].min(axis=1)
#         data['Volume'] = 1000
#         data = data.dropna()
        
#         self.minute_data = data
#         print(f"Загружено {len(self.minute_data)} минутных свечей")

#     def get_next_candle(self):
#         """Возвращает следующую 1-минутную свечу и обновляет 5-минутные."""
#         if self.current_idx >= len(self.minute_data):
#             self.current_idx = 0  # Зацикливаем данные
        
#         self.current_1min_candle = self.minute_data.iloc[self.current_idx]
#         self.current_idx += 1
        
#         # Формируем 5-минутную свечу
#         self._update_5min_candle()
        
#         return self.current_1min_candle, list(self.current_5min_candles)

#     def _update_5min_candle(self):
#         """Агрегирует 5 минутных свечей в одну 5-минутную."""
#         # Для простоты: берем последние 5 минутных свечей
#         start_idx = max(0, self.current_idx - 5)
#         end_idx = self.current_idx
        
#         if end_idx - start_idx < 5:
#             return  # Ждем накопления 5 свечей
        
#         segment = self.minute_data.iloc[start_idx:end_idx]
        
#         five_min_candle = {
#             'time': segment.index[-1],
#             'open': segment['Open'].iloc[0],
#             'high': segment['High'].max(),
#             'low': segment['Low'].min(),
#             'close': segment['Close'].iloc[-1],
#             'volume': segment['Volume'].sum()
#         }
        
#         # Обновляем последнюю свечу или добавляем новую
#         if (self.current_5min_candles and 
#             self.current_idx % 5 == 0):  # Каждая 5-я минута
#             self.current_5min_candles.append(five_min_candle)
#         elif not self.current_5min_candles:
#             self.current_5min_candles.append(five_min_candle)
#         else:
#             # Обновляем последнюю формирующуюся свечу
#             self.current_5min_candles[-1] = five_min_candle

# class TradeSimulator:
#     """Управление торговыми операциями и P&L."""
#     def __init__(self, initial_balance=10000):
#         self.balance = initial_balance
#         self.position = None  # None, 'long', 'short'
#         self.entry_price = 0
#         self.entry_time = None
#         self.position_size = 0
#         self.history = []

#     def open_position(self, pos_type, price, size_percent=10):
#         """Открытие позиции."""
#         if self.position is not None:
#             return f"Уже открыта позиция {self.position}"
        
#         self.position = pos_type
#         self.entry_price = price
#         self.position_size = (self.balance * size_percent / 100) / price
#         self.entry_time = datetime.now()
#         return f"Открыта {pos_type} позиция по {price:.2f}"

#     def close_position(self, current_price):
#         """Закрытие позиции и расчет P&L."""
#         if self.position is None:
#             return "Нет открытой позиции"
        
#         if self.position == 'long':
#             profit = (current_price - self.entry_price) * self.position_size
#         else:  # short
#             profit = (self.entry_price - current_price) * self.position_size
        
#         self.balance += profit
        
#         trade_info = {
#             'position': self.position,
#             'entry': self.entry_price,
#             'exit': current_price,
#             'profit': profit,
#             'duration': datetime.now() - self.entry_time,
#             'balance': self.balance
#         }
#         self.history.append(trade_info)
        
#         result = f"Закрыта {self.position} позиция. Прибыль: {profit:.2f}. Баланс: {self.balance:.2f}"
        
#         self.position = None
#         self.entry_price = 0
#         self.position_size = 0
#         self.entry_time = None
        
#         return result

#     def get_position_info(self, current_price):
#         """Возвращает информацию о текущей позиции."""
#         if self.position is None:
#             return {"position": None, "pnl": 0, "balance": self.balance}
        
#         if self.position == 'long':
#             pnl = (current_price - self.entry_price) * self.position_size
#         else:
#             pnl = (self.entry_price - current_price) * self.position_size
        
#         return {
#             "position": self.position,
#             "entry": self.entry_price,
#             "current": current_price,
#             "pnl": pnl,
#             "balance": self.balance + pnl
#         }



class TradingSimulatorApp(App):
    def build(self):
        self.title = "Trading Simulator"
        self.settings = Settings('SBER','TQBR','shares','stock',1,5,14)


        # Основной контейнер
        main_layout = BoxLayout(orientation='vertical')

        # Меню
        menu_layout = BoxLayout(size_hint_y=0.05)
        self.open_btn = Button(text='open')
        self.save_btn = Button(text='save')
        self.download_btn = Button(text='download')
        self.settings_btn = Button(text='settings')

        menu_layout.add_widget(self.open_btn)
        menu_layout.add_widget(self.save_btn)
        menu_layout.add_widget(self.download_btn)
        menu_layout.add_widget(self.settings_btn)

        # Верхняя панель информации
        info_layout = BoxLayout(size_hint_y=0.10)
        self.t_profit_label = Label(text="TotalProfit: 0", font_size=20)
        self.count_label = Label(text="Count: 0", font_size=20)
        self.curprofit_label = Label(text="CurProfit: 0", font_size=20)
        self.price_label = Label(text="Price: 0", font_size=20)
        self.position_label = Label(text="Position: 0", font_size=20)
        
        info_layout.add_widget(self.t_profit_label)
        info_layout.add_widget(self.count_label)
        info_layout.add_widget(self.curprofit_label)
        info_layout.add_widget(self.price_label)
        info_layout.add_widget(self.position_label)
        
        # # График
        self.chart = ChartWidget()
        chart_container = BoxLayout(size_hint_y=0.7)
        chart_container.add_widget(self.chart)
        
        # Панель управления
        control_layout = BoxLayout(size_hint_y=0.10)
        
        self.btn_prev = Button(text="PREV", background_color=(0.8, 0.8, 0.2, 1))
        self.btn_long = Button(text="+1", background_color=(0.2, 0.8, 0.2, 1))
        self.btn_close = Button(text="0", background_color=(0.5, 0.5, 0.8, 1))
        self.btn_short = Button(text="-1", background_color=(0.8, 0.2, 0.2, 1))
        self.btn_next = Button(text="NEXT", background_color=(0.8, 0.8, 0.2, 1))
        
        # self.btn_long.bind(on_press=self.open_long)
        # self.btn_short.bind(on_press=self.open_short)
        # self.btn_close.bind(on_press=self.close_position)
        # self.btn_next.bind(on_press=self.next_candle)
        
        control_layout.add_widget(self.btn_prev)
        control_layout.add_widget(self.btn_long)
        control_layout.add_widget(self.btn_close)
        control_layout.add_widget(self.btn_short)
        control_layout.add_widget(self.btn_next)
        
        # Панель скорости симуляции
        # speed_layout = BoxLayout(size_hint_y=0.05)
        # speed_label = Label(text="Скорость:")
        # self.speed_slider = Slider(min=1, max=10, value=1, step=1)
        # # self.speed_slider.bind(value=self.on_speed_change)
        # speed_layout.add_widget(speed_label)
        # speed_layout.add_widget(self.speed_slider)
        
        # История торгов
        # self.history_label = Label(
        #     text="История сделок будет здесь...",
        #     size_hint_y=0.1,
        #     font_size=14,
        #     halign='left',
        #     valign='top'
        # )
        # self.history_label.bind(size=self.history_label.setter('text_size'))
        
        # Сборка интерфейса
        main_layout.add_widget(menu_layout)
        main_layout.add_widget(info_layout)
        main_layout.add_widget(chart_container)
        main_layout.add_widget(control_layout)
        
        # # Инициализация симуляторов
        # self.data_sim = DataSimulator(ticker="AAPL", start_date="2024-01-01")
        # self.trade_sim = TradeSimulator(initial_balance=10000)
        
        # Таймер для автоматического обновления
        # self.simulation_speed = 1
        # self.simulation_event = Clock.schedule_interval(
        #     self.auto_update, 
        #     1.0 / self.simulation_speed
        # )
        
        # Загрузка первой свечи
        # self.next_candle(None)
        
        return main_layout

    def reset_data(self,file):
        ...

    def menu_open(self):
        ...
    def menu_save(self):
        ...
    def menu_download(self):
        loader = ApiMoexLoader(
            self.settings.symbol,
            self.settings.board,
            self.settings.market,
            self.settings.engine
            )
        today = date.today()
        start_date = str(today - timedelta(days=self.settings.days))
        loader.save_df(start_date,timeframe=self.settings.tf_child,folder_save='data/charts')


    def menu_settings(self):
        ...

    # def auto_update(self, dt):
    #     """Автоматическое обновление данных."""
    #     self.next_candle(None)

    # def next_candle(self, instance):
    #     """Загрузка следующей свечи."""
    #     minute_candle, five_min_candles = self.data_sim.get_next_candle()
        
    #     # Обновляем график
    #     self.chart.update_candles(five_min_candles)
        
    #     # Обновляем информацию о позиции
    #     current_price = minute_candle['Close']
    #     pos_info = self.trade_sim.get_position_info(current_price)
        
    #     self.balance_label.text = f"Баланс: ${pos_info['balance']:.2f}"
    #     if pos_info['position']:
    #         self.position_label.text = (
    #             f"Позиция: {pos_info['position'].upper()} "
    #             f"({pos_info['entry']:.2f})"
    #         )
    #         self.pnl_label.text = f"P&L: ${pos_info['pnl']:.2f}"
            
    #         # Цвет P&L
    #         self.pnl_label.color = (0.2, 0.8, 0.2, 1) if pos_info['pnl'] >= 0 else (0.8, 0.2, 0.2, 1)
    #     else:
    #         self.position_label.text = "Позиция: Нет"
    #         self.pnl_label.text = "P&L: $0.00"
    #         self.pnl_label.color = (1, 1, 1, 1)

    # def open_long(self, instance):
    #     """Открытие длинной позиции."""
    #     current_price = self.data_sim.current_1min_candle['Close']
    #     result = self.trade_sim.open_position('long', current_price, 10)
    #     self.update_history(result)
    #     self.next_candle(None)

    # def open_short(self, instance):
    #     """Открытие короткой позиции."""
    #     current_price = self.data_sim.current_1min_candle['Close']
    #     result = self.trade_sim.open_position('short', current_price, 10)
    #     self.update_history(result)
    #     self.next_candle(None)

    # def close_position(self, instance):
    #     """Закрытие текущей позиции."""
    #     current_price = self.data_sim.current_1min_candle['Close']
    #     result = self.trade_sim.close_position(current_price)
    #     self.update_history(result)
    #     self.next_candle(None)

    # def update_history(self, message):
    #     """Обновление истории сделок."""
    #     current_text = self.history_label.text
    #     new_entry = f"[{datetime.now().strftime('%H:%M:%S')}] {message}"
        
    #     # Ограничиваем историю последними 5 записями
    #     history_lines = current_text.split('\n')
    #     if len(history_lines) > 5:
    #         history_lines = history_lines[-5:]
        
    #     history_lines.append(new_entry)
    #     self.history_label.text = '\n'.join(history_lines)

    # def on_stop(self):
    #     """Остановка приложения."""
    #     self.simulation_event.cancel()

if __name__ == '__main__':
    TradingSimulatorApp().run()