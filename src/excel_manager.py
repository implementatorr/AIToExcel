import xlwings as xw
from xlwings.main import Range
import time
from src.gpt_handler import get_gpt_response
from src.config import ERROR_FLAG, AUTO_SAVE, GPT_TRIGGER
from src.utils import logger


class ExcelProcessing:
    def __init__(self, file_name: str = None):
        # Wait until at least one Excel app is running
        while not xw.apps:
            logger.info("Waiting for Excel to start...")
            time.sleep(2)

        # Take the active Excel app (visible to the user)
        try:
            self.app = xw.apps.active
            self.cell_obj_color = None
            self.cell_obj_font_color = None
        except Exception as e:
            logger.error(f"Failed to open workbook (maybe Protected View): {e}")    

        try:
            if file_name:
                try:
                    self.workbook = self.app.books[file_name]
                    logger.info(f"Workbook '{file_name}' attached to existing instance.")
                except KeyError:
                    self.workbook = self.app.books.open(file_name)
                    logger.info(f"Workbook '{file_name}' opened from disk.")
            else:
                self.workbook = self.app.books.active
                logger.info("Using currently active workbook.")
        except Exception as e:
            logger.error(f"Failed to open workbook (maybe Protected View): {e}")
            self.workbook = None
            self.sheet = None
            return

        # Take the active sheet if workbook opened successfully
        if self.workbook:
            try:
                self.sheet = self.workbook.sheets.active
                logger.info(f"Active sheet: {self.sheet.name}")
            except Exception as e:
                logger.error(f"Failed to get active sheet: {e}")
                self.sheet = None

    def get_active_cell(self):
        active_cell = self.app.api.ActiveCell
        rng = self.sheet.range(active_cell.Address)
        logger.info(f"Active cell: {rng.address} | Value: {rng.value}")
        return rng

    def format_cell(self, cell_obj: Range) -> str:
        return str(cell_obj.value).replace(GPT_TRIGGER, '')

    def get_loading_status(self, cell_obj: Range):
        if ERROR_FLAG:
            cell_obj.color = (255, 255, 0)
            cell_obj.value = "Thinking..."
            logger.debug(f"Cell {cell_obj.address} set to 'Thinking...' with yellow background.")

    def get_old_value(self, cell_obj: Range, old_cell: str):
        cell_obj.color = self.cell_obj_color
        cell_obj.font.color = self.cell_obj_font_color
        cell_obj.value = old_cell
        logger.debug(f"Restored old value in {cell_obj.address}: {old_cell}")

    def get_error_status(self, cell_obj: Range, error_msg: str):
        cell_obj.color = (255, 0, 0)
        cell_obj.font.color = 0xFFFFFF
        cell_obj.value = error_msg
        logger.error(f"Cell {cell_obj.address} set to error state: {error_msg}")

    def change_active_cell(self):
        try:
            cell_obj = self.get_active_cell()
        except Exception as e:
            logger.error(f"Failed to open workbook (maybe Protected View): {e}")    
            return    

        if GPT_TRIGGER in str(cell_obj.value):
            old_value = str(cell_obj.value)
            old_color = cell_obj.color
            old_font_color = cell_obj.font.color

            formatted_cell = self.format_cell(cell_obj)
            self.get_loading_status(cell_obj)

            gpt_responce: dict = get_gpt_response(formatted_cell)
            str_gpt_responce = gpt_responce.get("text")

            if gpt_responce.get("success"):
                logger.info(f"Updating {cell_obj.address}: {cell_obj.value} -> {str_gpt_responce}")
                cell_obj.value = str_gpt_responce
                cell_obj.color = old_color
                cell_obj.font.color = old_font_color
            else:
                logger.warning(f"GPT failed for {cell_obj.address}: {str_gpt_responce}")
                if ERROR_FLAG:
                    self.get_error_status(cell_obj, str_gpt_responce)
                    time.sleep(3)

                cell_obj.value = old_value.replace(GPT_TRIGGER, "")
                cell_obj.color = old_color
                cell_obj.font.color = old_font_color

            if AUTO_SAVE:
                self.workbook.save()
                logger.info("Workbook saved automatically.")

    def close(self):
        if self.workbook:
            logger.info(f"Closing workbook: {self.workbook.name}")
            self.workbook.close()
        if self.app:
            logger.info("Closing Excel application.")
            self.app.quit()



