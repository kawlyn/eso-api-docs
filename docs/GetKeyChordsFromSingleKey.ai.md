+++
title = "GetKeyChordsFromSingleKey"
api_version = "101051"
category = "General"
+++

# GetKeyChordsFromSingleKey

Returns a table of key chords associated with a single key code.

## Signature

```lua
GetKeyChordsFromSingleKey(key)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] | The single key code to check for chords. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyChord | [KeyCode|#KeyCode] | A table of key codes representing the chords associated with the input key. |

## Example

```lua
local chordedKeys = {GetKeyChordsFromSingleKey(key)}
