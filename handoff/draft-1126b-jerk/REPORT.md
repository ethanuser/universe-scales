# Jerk description and source pass

Three displayed stubs were promoted using explicit design limits and profile settings. Existing observation IDs were retained by keeping each legacy subject key. Values are categorized as derived scenario/design references, not measurements. The robot label now identifies the sourced limit rather than a typical pick-and-place cycle.

## Value changes

| Item | Old value (m/s³) | New value (m/s³) | Traceable basis |
| --- | ---: | ---: | --- |
| Passenger train station departure | 20 | 0.5 | HS2 Rev P11 requirement TTS-409, normal longitudinal operation including ordinary traction. [Specification PDF](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/794108/HS2-HS2-RR-SPE-000-000007_P11_TTS_Main_Body__External_.pdf) |
| Passenger elevator start | 1 | 0.8 | Elevate software's high-performance automatic profile table, 1.00 m/s row; acceleration setting 0.4 m/s². [Profile documentation](https://elevate-desktop.freshdesk.com/support/solutions/articles/203000003186-speed-acceleration-and-jerk) |
| Robot arm translation jerk limit | 10 | 4,500 | Manufacturer control-interface specification, FR3 Cartesian translation maximum; not joint or rotational jerk. [Robot limits](https://frankarobotics.github.io/docs/robot_specifications.html) |

## Deferred displayed stubs

These remain unchanged because the available source material did not establish a numeric jerk value for the named scenario and its conditions: Glacier Flow, Hospital Bed Adjustment, Shinkansen Departure, Wheelchair start, City bus braking, Wheelchair Stop, Car lane change, Drone Punch-Out, Roller coaster crest transition, Amusement Ride Drop Transition, Skateboard Hitting a Curb, Boxer Punch Onset, Rocket launch, Pothole Impact in a Car, and Whip Crack Tip Motion. In particular, no punch value was estimated. Other new scenarios were not added.

Integration placed the changes in the existing legacy inputs and metadata
instead of adding curated duplicates. The three original display IDs remain
the identities for these observations.
