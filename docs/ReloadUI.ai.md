+++
title = "ReloadUI"
api_version = "101051"
category = "General"
+++

# ReloadUI

Reloads the user interface, optionally specifying the UI context to reload.

## Signature

```lua
ReloadUI(*string* _guiName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guiName | string | The UI context to reload (e.g., "ingame"). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ReloadUI("ingame")
