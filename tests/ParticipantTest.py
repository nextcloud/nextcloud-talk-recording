#
# SPDX-FileCopyrightText: 2026 Nextcloud contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
#

"""Tests for the browser used to join a recorded call."""

import logging

from nextcloud.talk.recording.Participant import SeleniumHelper


def testFirefoxKioskWithoutWindowManager(mocker):
    """Use the full display even when Xvfb has no window manager."""
    firefoxDriver = mocker.patch('nextcloud.talk.recording.Participant.FirefoxDriver')
    mocker.patch('nextcloud.talk.recording.Participant.BiDiLogsHelper')
    helper = SeleniumHelper(logging.getLogger(), False)

    helper.startFirefox(1280, 720, {}, None, None, '')

    options = firefoxDriver.call_args.kwargs['options']
    assert '--kiosk' in options.arguments
    assert options.preferences.get('full-screen-api.ignore-widgets') is True
