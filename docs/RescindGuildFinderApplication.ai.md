+++
title = "RescindGuildFinderApplication"
api_version = "101051"
category = "Guilds"
+++

# RescindGuildFinderApplication

Cancels a guild finder application based on the provided index.

## Signature

```lua
RescindGuildFinderApplication(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | Index of the guild finder application to rescind. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rescinded | bool | True if the application was rescinded, false otherwise. |

## Example

```lua
RescindGuildFinderApplication(dialog.data.index)
