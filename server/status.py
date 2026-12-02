#!/usr/bin/env python3
#
# Copyright (C) 2026 flyinghead
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
import dcnet
import requests
import threading

GameId = "segarally2"
CONFDIR = "/usr/local/etc/dcnet"
CONF_FILE = CONFDIR + "/status.conf"
Config = {}
statusUrl = ""
initialized = False
statusThread = None
stopEvent = None

def init():
    global statusUrl, initialized, Config, statusThread, stopEvent
    if initialized:
        return
    Config = dcnet.readConfig(CONF_FILE)
    statusUrl = Config.get("mgmt-status-url", [""])[0]
    updateInterval = float(Config.get("update-interval", ["300"])[0])
    if updateInterval <= 0:
        raise ValueError("update-interval must be greater than zero")
    stopEvent = threading.Event()
    statusThread = threading.Thread(
        target=updateStatus, args=(stopEvent, updateInterval), name="status-updater"
    )
    statusThread.start()
    initialized = True

def term():
    global initialized, statusThread, stopEvent
    if statusThread is None:
        return
    stopEvent.set()
    statusThread.join()
    statusThread = None
    stopEvent = None
    initialized = False

def updateStatus(stopEvent, updateInterval):
    reset()
    while not stopEvent.wait(updateInterval):
        ping()

def postId(url, id):
    headers = {
        "Content-Type": "application/json"
    }
    body = {"id": id}
    try:
        requests.post(url, headers=headers, json=body)
    except requests.RequestException as e:
        print(f"Error posting status to {url}: {e}")

def reset(serverId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/reset"
    postId(url, serverId)

def ping(serverId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/ping"
    postId(url, serverId)

def createGame(gameId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/creategame"
    postId(url, gameId)

def deleteGame(gameId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/deletegame"
    postId(url, gameId)

def postJoinLeave(url, gameId, ip, port, playerName):
    if not statusUrl:
        return
    body = {"id": gameId, "ip": ip, "port": port, "name": playerName}
    headers = {
        "Content-Type": "application/json"
    }
    try:
        requests.post(url, headers=headers, json=body)
    except requests.RequestException as e:
        print(f"Error posting status to {url}: {e}")

def join(ip, port, playerName, gameId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/join"
    postJoinLeave(url, gameId, ip, port, playerName)

def leave(ip, port, playerName, gameId = GameId):
    if not statusUrl:
        return
    url = statusUrl + "/game/leave"
    postJoinLeave(url, gameId, ip, port, playerName)
