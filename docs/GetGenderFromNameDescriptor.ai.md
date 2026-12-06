+++
title = "GetGenderFromNameDescriptor"
api_version = "101051"
category = "General"
+++

# GetGenderFromNameDescriptor

Returns the gender associated with a given character name.

## Signature

```lua
GetGenderFromNameDescriptor(string nameDescriptor)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nameDescriptor | string | The character name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | [Gender] | The gender associated with the character name. |

## Example

```lua
local gender = GetGenderFromNameDescriptor(characterName)
