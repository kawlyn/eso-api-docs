+++
title = "GetRunestoneSoundInfo"
api_version = "101051"
category = "General"
+++

# GetRunestoneSoundInfo

Retrieves the sound file name and duration associated with a specific runestone slot.

## Signature

```lua
GetRunestoneSoundInfo([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID of the runestone. |
| slotIndex | integer | The slot index of the runestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| soundName | string | The name of the sound file to play. |
| soundLength | integer | The duration of the sound in milliseconds. |

## Example

```lua
local soundName, soundLength = GetRunestoneSoundInfo(BAG_BACKPACK, 1)
