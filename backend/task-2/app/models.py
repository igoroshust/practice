from django.db import models


class DispType(models.TextChoices):
    ДВ1 = 'ДВ1', 'Диспансеризация 1x3'
    ДВ3 = 'ДВ3', 'Диспансеризация 1x2'
    ОПВ = 'ОПВ', 'Профилактический медицинский осмотр'
    ДН = 'ДН', 'Диспансерное наблюдение'


class V005(models.TextChoices):
    М = 'М', 'Мужской'
    Ж = 'Ж', 'Женский'


class QuarterTypes(models.TextChoices):
    Q1 = '1', 'I квартал'
    Q2 = '2', 'II квартал'
    Q3 = '3', 'III квартал'
    Q4 = '4', 'IV квартал'


class ZGLV(models.Model):
    """Заголовок файла"""
    version = models.CharField(max_length=5, verbose_name='Версия взаимодействия')
    data = models.DateField(verbose_name='Дата')
    filename = models.CharField(max_length=26, verbose_name='Имя файла без расширения')
    year = models.PositiveIntegerField(verbose_name='Год проведения профилактических мероприятий')
    code_mo = models.CharField(max_length=6, verbose_name='Реестровый номер медицинской организации')

    class Meta:
        verbose_name = 'Заголовок файла'
        verbose_name_plural = 'Заголовки файлов'


class EVENT(models.Model):
    """Мероприятия"""
    zglv = models.ForeignKey(ZGLV, on_delete=models.CASCADE, verbose_name='Заголовок файла')
    disp = models.CharField(max_length=3, choices=DispType.choices, verbose_name='Тип профилактического мероприятия')
    kol_m = models.PositiveIntegerField(verbose_name='Количество сведений о мужчинах')
    kol_w = models.PositiveIntegerField(verbose_name='Количество сведений о женщинах')

    class Meta:
        verbose_name = 'Мероприятие'
        verbose_name_plural = 'Мероприятия'


class Pers(models.Model):
    """Пациент"""
    event = models.ForeignKey(EVENT, on_delete=models.CASCADE, verbose_name='Мероприятие')
    n_zap = models.PositiveIntegerField(verbose_name='Номер позиции записи')
    id_pac = models.CharField(max_length=36, verbose_name='Код записи о застрахованном лице')
    w = models.CharField(max_length=1, choices=V005.choices, verbose_name='Пол')
    dr = models.DateField(verbose_name='Дата рождения ЗЛ')
    smo = models.CharField(max_length=5, verbose_name='Реестровый номер СМО')
    vpolis = models.CharField(max_length=1, verbose_name="Тип документа, подтверждающего факт страхования по ОМС")
    spolis = models.CharField(max_length=10, verbose_name="Серия документа, подтверждающего факт страхования по ОМС")
    npolis = models.CharField(max_length=16, verbose_name="Номер документа, подтверждающего факт страхования по ОМС")
    quarter = models.CharField(max_length=1, null=True, blank=True, choices=QuarterTypes.choices, verbose_name="Квартал")
    month = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Месяц")
    lpu1 = models.CharField(max_length=3, verbose_name="Код подразделения, к которому прикреплён застрахованный")
    depth = models.CharField(max_length=10, verbose_name="Код терапевтического участка, к которому прикреплен застрахованный")
    ss_doc = models.CharField(max_length=11, null=True, blank=True, verbose_name="СНИЛС участкового врача")
    ss_doc_d = models.CharField(max_length=11, null=True, blank=True, verbose_name="СНИЛС врача осуществляющего диспансерное наблюдение")
    prvs_d = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Специальность врача, осуществляющего диспансерное наблюдение")
    ds_d = models.CharField(max_length=3, null=True, blank=True, verbose_name="Диагноз заболевания")
    place_d = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Место проведения диспансерного наблюдения")
    id_tfoms = models.CharField(max_length=36, null=True, blank=True, verbose_name="Код застрахованного лица, заполненный ТФОМС")
    comment = models.CharField(max_length=250, null=True, blank=True, verbose_name="Служебное поле")

    class Meta:
        verbose_name = 'Персональные данные'
        verbose_name_plural = 'Персональные данные пациентов'


class Contacts(models.Model):
    """Контакты"""
    pers = models.ForeignKey(Pers, on_delete=models.CASCADE, verbose_name='Пациент')
    phone_f = models.CharField(max_length=11, null=True, blank=True, verbose_name="Номер телефона фиксированной связи")
    phone_m = models.CharField(max_length=11, null=True, blank=True, verbose_name="Номер мобильного телефона")
    email = models.CharField(max_length=50, null=True, blank=True, verbose_name="Электронная почта")
    address = models.CharField(max_length=250, null=True, blank=True, verbose_name="Адрес места жительства")

    class Meta:
        verbose_name = 'Контакты'
        verbose_name_plural = 'Контакты пациентов'
