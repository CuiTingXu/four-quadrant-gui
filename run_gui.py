#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
四象限GUI应用程序启动脚本
"""

import os
import sys
from four_quadrant_gui import FourQuadrantGUI
import tkinter as tk

def main():
    """启动四象限GUI应用程序"""
    root = tk.Tk()
    app = FourQuadrantGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()